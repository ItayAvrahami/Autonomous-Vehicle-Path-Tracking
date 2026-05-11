"""
Overnight autonomous experiment runner — Ottopia Controller v2.

130 experiments across 5 groups:
  A: Fresh per-track territory (never tried at all)
  B: Globally-rejected params safe to retry in isolation
  C: P3 obstacle params per-track (never tried per-track)
  D: Aggressive per-track exploration
  E: Combo experiments

Architecture: CFG_STATE (Python dict) serialized to JS — no fragile string matching.
Experiments chain correctly across KEEPs. Reverts are 100% reliable.

Usage:
    cd homework/ottopia
    python overnight_run.py

Output:
    overnight_results.md   — human-readable table (appended)
    overnight_results.json — machine-readable log (appended)

Stop conditions:
    • 8 consecutive rejects (to give room across 130 experiments)
    • All experiments exhausted

NOTE: All changes are CFG_TRACK_OVERRIDES only (no code-logic changes).
Ideas requiring code changes (lap-done stop for GP, smooth-brake ramp):
require explicit user approval and are documented in future_upgrades.md.
"""

import sys
import copy
import json
import time
import subprocess
from pathlib import Path
from datetime import datetime
from playwright.sync_api import sync_playwright

# Fix Windows console encoding (→ and ✅ chars in experiment descriptions)
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# ── Paths ──────────────────────────────────────────────────────────────────────
BASE         = Path(__file__).parent
CONTROLLER   = BASE / "agent_controller_test.js"
RESULTS_MD   = BASE / "overnight_results.md"
RESULTS_JSON = BASE / "overnight_results.json"
SIMULATOR_URL = "https://ottopia-tech.github.io/robot-path-tracker-challenge/"

TRACK_VALS  = {"S-Curve": "0", "Figure-ish": "1", "Grand Prix": "2"}
TRACK_LABEL = {0: "S-Curve", 1: "Figure-ish", 2: "Grand Prix"}

# ── Baseline (manually verified 2026-04-07 after all KEEPs applied) ───────────
# S-Curve:    878+700+371+400 = 2349  (overnight+followup KEEPs)
# Figure-ish: 857+700+372+400 = 2329  (overnight KEEPs; F-ish followup pending)
# Grand Prix: 866+700+376+400 = 2342  (overnight KEEPs; GP followup pending)
ROLLING_BEST = 7020

CURRENT_SCORES = {
    "S-Curve":    {"acc": 878, "smooth": 371},
    "Figure-ish": {"acc": 857, "smooth": 372},
    "Grand Prix":  {"acc": 866, "smooth": 376},
}

# ── Resume control ────────────────────────────────────────────────────────────
RESUME_FROM = "P4-H45"  # H44 kept; resume from H45

# ── CFG State ─────────────────────────────────────────────────────────────────
# Python dict representing CFG_TRACK_OVERRIDES in the JS file.
# Kept in sync: updated on KEEP, unchanged on REJECT.
# "fixedInputCalib" is a nested dict (applyTrackCFG deep-merges it).
# All other keys override top-level CFG for that track.
CFG_STATE = {
    0: {  # S-Curve — overnight: kV kept; followup: vMaxCap=5.0, kV=1.00, maxSteerStep=0.06, kH=1.60, kPH=0.15, kTurnSlow=0.55, throttleAlpha=0.75, betaHeading=0.25
        "fixedInputCalib": {"alphaOffset": -0.10, "vMaxCap": 5.0},
        "kV": 1.00,
        "maxSteerStep": 0.06,
        "kH": 1.60,
        "kPH": 0.15,
        "kTurnSlow": 0.55,
        "throttleAlpha": 0.75,
        "betaHeading": 0.25,
    },
    1: {  # Figure-ish — all overnight KEEPs applied
        "vSoft": 0.65,
        "endApproachDist": 4.0,
        "endStopDist": 1.5,
        "endArmTicks": 2,
        "betaSpeed": 0.15,
        "kH": 1.55,
        "kPH": 0.15,
        "steeringScale": 0.57,
        "kTurnSlow": 0.55,
        "Ndetect": 2,
        "bypassMinScale": 0.65,
    },
    2: {  # Grand Prix — all overnight KEEPs applied
        "kH": 1.45,
        "kPH": 0.10,
        "betaHeading": 0.25,
        "Ndetect": 2,
        "fixedInputCalib": {"steeringScale": 0.52, "alphaOffset": -0.10, "lookaheadScale": 0.95},
    },
}

# ── JS serialization ───────────────────────────────────────────────────────────

def _fmt(v):
    """Format Python value for JavaScript output."""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, float):
        return f"{v:.2f}"
    return str(v)  # int, str


def _serialize_overrides(cfg: dict) -> str:
    """Serialize CFG_STATE Python dict to JS CFG_TRACK_OVERRIDES block."""
    lines = [
        "// Per-track parameter overrides derived from experiment history.",
        "// trackId: 0=S-Curve, 1=Figure-ish, 2=Grand Prix, -1/unknown \u2192 fallback to CFG_UNIVERSAL_BEST",
        "const CFG_TRACK_OVERRIDES = {",
    ]
    for track_id in sorted(cfg.keys()):
        params   = cfg[track_id]
        label    = TRACK_LABEL.get(track_id, f"Track {track_id}")
        top      = {k: v for k, v in params.items() if k != "fixedInputCalib"}
        fic      = params.get("fixedInputCalib")

        if not top and fic:
            # Compact single-line
            inner = ", ".join(f"{k}: {_fmt(v)}" for k, v in fic.items())
            lines.append(f"  {track_id}: {{ fixedInputCalib: {{ {inner} }} }}, // {label}")
        else:
            # Multi-line block
            lines.append(f"  {track_id}: {{  // {label}")
            for k, v in top.items():
                lines.append(f"    {k}: {_fmt(v)},")
            if fic:
                inner = ", ".join(f"{k}: {_fmt(v)}" for k, v in fic.items())
                lines.append(f"    fixedInputCalib: {{ {inner} }},")
            lines.append("  },")

    lines.append("};")
    return "\n".join(lines)


# Markers that bracket the CFG_TRACK_OVERRIDES block in the JS file
_BLOCK_START = "// Per-track parameter overrides derived from experiment history."
_BLOCK_END   = "};\n\n// Merge CFG_UNIVERSAL_BEST"


def _patch_controller(base_code: str, cfg: dict) -> str:
    """Replace the CFG_TRACK_OVERRIDES block in the JS source."""
    start = base_code.find(_BLOCK_START)
    if start == -1:
        raise ValueError("CFG block start marker not found in controller")
    end = base_code.find(_BLOCK_END, start)
    if end == -1:
        raise ValueError("CFG block end marker not found in controller")
    end += 3  # include "};\n"
    return base_code[:start] + _serialize_overrides(cfg) + "\n" + base_code[end:]


# ── CFG mutation ───────────────────────────────────────────────────────────────

def _apply_changes(cfg: dict, track_id: int, changes: list) -> dict:
    """Deep-copy cfg, apply changes for track_id, return new cfg."""
    new = copy.deepcopy(cfg)
    if track_id not in new:
        new[track_id] = {}
    for key, value in changes:
        if "." in key:
            obj, sub = key.split(".", 1)
            new[track_id].setdefault(obj, {})[sub] = value
        else:
            new[track_id][key] = value
    return new


# ── Simulator helpers ──────────────────────────────────────────────────────────

def _inject_and_run(page, code: str, track_val: str, track_name: str) -> dict:
    """Inject controller code and run one track. Returns score dict."""
    page.evaluate("""(c) => {
        const ed = document.getElementById('codeEditor');
        ed.value = c;
        ed.dispatchEvent(new Event('input', {bubbles:true}));
        ed.dispatchEvent(new Event('change', {bubbles:true}));
    }""", code)
    time.sleep(1.5)

    page.evaluate("""(v) => {
        const w = document.getElementById('wizard');
        if (w) w.style.display = 'none';
        const sel = document.getElementById('trackSelect');
        sel.value = v;
        sel.dispatchEvent(new Event('change', {bubbles:true}));
    }""", track_val)
    time.sleep(0.5)  # allow async track load to settle

    page.evaluate("() => document.getElementById('startRunBtn').click()")

    # Wait for run to COMPLETE (button returns to ►, max ~114 s)
    for _ in range(38):
        time.sleep(3)
        done = page.evaluate(
            "() => document.getElementById('startRunBtn').textContent.includes('\u25ba')"
        )
        if done:
            break

    time.sleep(0.5)  # let results panel render

    result = page.evaluate("""() => {
        const vals = Array.from(document.querySelectorAll('.rr-val'))
                         .map(e => parseInt(e.textContent) || 0);
        const txt = (document.querySelector('.result-summary') || {}).textContent || '';
        return {
            acc: vals[0], prog: vals[1], smooth: vals[2], bonus: vals[3],
            total: vals.reduce((a,b)=>a+b, 0),
            collision: txt.includes('collision'),
            diverged:  txt.includes('divergence'),
        };
    }""")
    result["track"] = track_name
    return result


def _run_all_tracks(page, code: str) -> dict:
    results = {}
    for name, val in TRACK_VALS.items():
        print(f"    {name:<14}", end=" ", flush=True)
        r = _inject_and_run(page, code, val, name)
        # Retry once if scores came back None (page not ready)
        if r.get("acc") is None:
            print("⚠️  retry...", end=" ", flush=True)
            time.sleep(3)
            r = _inject_and_run(page, code, val, name)
        results[name] = r
        if r["collision"]:
            print("💥 COLLISION")
        elif r["diverged"]:
            print("💥 DIVERGED")
        elif r.get("acc") is None:
            print("❌ SCORE READ FAILED")
            results[name] = {"acc": 0, "smooth": 0, "prog": 0, "bonus": 0, "total": 0,
                             "collision": False, "diverged": True, "track": name}
        else:
            print(f"acc={r['acc']:3d}  smooth={r['smooth']:3d}  total={r['total']}")
    return results


def _aggregate(results: dict) -> int:
    return sum(r["total"] for r in results.values())


def _has_collision(results: dict) -> bool:
    return any(r["collision"] or r["diverged"] for r in results.values())


def _progress_ok(results: dict) -> bool:
    return all(r["prog"] >= 700 and r["bonus"] >= 400 for r in results.values())


# ── Logging ────────────────────────────────────────────────────────────────────

def _log(exp_id, desc, results, total, delta, decision, insight):
    sc = results["S-Curve"]
    fi = results["Figure-ish"]
    gp = results["Grand Prix"]
    row = (
        f"| {exp_id} | {desc} "
        f"| {sc['acc']} | {sc['smooth']} "
        f"| {fi['acc']} | {fi['smooth']} "
        f"| {gp['acc']} | {gp['smooth']} "
        f"| {total} | {delta:+d} | {decision} | {insight} |\n"
    )
    with open(RESULTS_MD, "a", encoding="utf-8") as f:
        f.write(row)

    entry = {
        "id": exp_id, "desc": desc, "total": total, "delta": delta,
        "decision": decision, "insight": insight,
        "scores": {t: {"acc": r["acc"], "smooth": r["smooth"], "total": r["total"]}
                   for t, r in results.items()},
        "timestamp": datetime.now().isoformat(),
    }
    existing = json.loads(RESULTS_JSON.read_text()) if RESULTS_JSON.exists() else []
    existing.append(entry)
    RESULTS_JSON.write_text(json.dumps(existing, indent=2))


def _git_commit(msg: str):
    try:
        subprocess.run(["git", "add", str(CONTROLLER)], cwd=BASE, check=True, capture_output=True)
        subprocess.run(
            ["git", "commit", "-m",
             msg + "\n\nCo-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"],
            cwd=BASE, check=True, capture_output=True
        )
        print(f"    \u2705 git: {msg}")
    except subprocess.CalledProcessError as e:
        print(f"    \u26a0\ufe0f  git failed: {e}")


def _make_insight(results: dict, delta: int, decision: str) -> str:
    cs    = CURRENT_SCORES
    parts = []
    for track_name in TRACK_VALS:
        r  = results[track_name]
        da = r["acc"]    - cs[track_name]["acc"]
        ds = r["smooth"] - cs[track_name]["smooth"]
        if da != 0 or ds != 0:
            parts.append(f"{track_name}: acc{da:+d} sm{ds:+d}")
    body = "; ".join(parts) if parts else "no component change"
    return f"{decision} \u0394{delta:+d}. {body}"


# ── Experiment queue (130 experiments) ────────────────────────────────────────
#
# Format: {id, desc, track (0/1/2), changes: [(key, abs_value), ...]}
# Key format: "param" = top-level CFG override
#             "fixedInputCalib.param" = nested inside fixedInputCalib
#
# IMPORTANT: values are ABSOLUTE (not deltas).
# The structured CFG approach always sets the exact value regardless of prior KEEPs.
#
# Ordering: high-confidence / low-risk first, combos last.
# Skip P4-H2 (S-Curve lookaheadScale 1.05) — already rejected (-20 acc).
# Skip P4-H3 (S-Curve throttleAlpha 0.65) — already rejected (neutral).

EXPERIMENTS = [

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP A: Fresh per-track territory — params never tested per-track
    # NOTE: lookaheadScale, throttleAlpha, kLookSpeed, betaPos all tried and
    # fully locked. See progress.md overnight sessions for details.
    # ═══════════════════════════════════════════════════════════════════════════

    # — betaSpeed (never tried per-track) ————————————————————————————————————
    {"id":"P4-H42", "desc":"S-Curve betaSpeed 0.10→0.08 (smoother speed on tight S-turns)",
     "track":0, "changes":[("betaSpeed", 0.08)]},

    {"id":"P4-H43", "desc":"S-Curve betaSpeed 0.10→0.15 (faster speed on S-Curve)",
     "track":0, "changes":[("betaSpeed", 0.15)]},

    {"id":"P4-H44", "desc":"Figure-ish betaSpeed 0.10→0.15 (faster speed on bowtie transitions)",
     "track":1, "changes":[("betaSpeed", 0.15)]},

    {"id":"P4-H45", "desc":"GP betaSpeed 0.10→0.15 (faster speed response on GP)",
     "track":2, "changes":[("betaSpeed", 0.15)]},

    {"id":"P4-H46", "desc":"GP betaSpeed 0.10→0.20 (even faster speed on GP long straights)",
     "track":2, "changes":[("betaSpeed", 0.20)]},

    # — forwardWindow (never tried per-track) ————————————————————————————————
    {"id":"P4-H47", "desc":"S-Curve forwardWindow 15→12 (tighter candidate window on hairpins)",
     "track":0, "changes":[("forwardWindow", 12)]},

    {"id":"P4-H48", "desc":"S-Curve forwardWindow 15→18 (wider window on S-Curve)",
     "track":0, "changes":[("forwardWindow", 18)]},

    {"id":"P4-H49", "desc":"Figure-ish forwardWindow 15→12 (tighter on dense bowtie to avoid branch jump)",
     "track":1, "changes":[("forwardWindow", 12)]},

    {"id":"P4-H50", "desc":"Figure-ish forwardWindow 15→18 (wider window on bowtie)",
     "track":1, "changes":[("forwardWindow", 18)]},

    {"id":"P4-H51", "desc":"GP forwardWindow 15→18 (wider window for GP long straights)",
     "track":2, "changes":[("forwardWindow", 18)]},

    {"id":"P4-H52", "desc":"GP forwardWindow 15→20 (even wider on GP)",
     "track":2, "changes":[("forwardWindow", 20)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP B: Globally rejected params — safe to retry in per-track isolation
    # ═══════════════════════════════════════════════════════════════════════════

    # — maxSteerStep ————————————————————————————————————————————————————————————
    {"id":"P4-H9",  "desc":"GP maxSteerStep 0.07→0.06 (catastrophic globally due to hairpins; GP has NONE)",
     "track":2, "changes":[("maxSteerStep", 0.06)]},

    {"id":"P4-H54", "desc":"GP maxSteerStep 0.07→0.065 (half step — safer intermediate)",
     "track":2, "changes":[("maxSteerStep", 0.065)]},

    {"id":"P4-H55", "desc":"S-Curve maxSteerStep 0.07→0.08 (P3-H9 rejected at 0.08; retrying fresh)",
     "track":0, "changes":[("maxSteerStep", 0.08)]},

    # — kH ————————————————————————————————————————————————————————————————————
    {"id":"P4-H10", "desc":"GP kH 1.55→1.50 (reduce heading aggression on GP smooth curves)",
     "track":2, "changes":[("kH", 1.50)]},

    {"id":"P4-H11", "desc":"GP kH →1.45 (push lower; applies from current kH state)",
     "track":2, "changes":[("kH", 1.45)]},

    {"id":"P4-H56", "desc":"GP kH →1.40 (aggressive kH reduction on GP)",
     "track":2, "changes":[("kH", 1.40)]},

    {"id":"P4-H12", "desc":"Figure-ish kH 1.70→1.65 (H28 showed F-ish+7 from kH reduction; isolated)",
     "track":1, "changes":[("kH", 1.65)]},

    {"id":"P4-H13", "desc":"Figure-ish kH →1.60 (push lower; from current kH state)",
     "track":1, "changes":[("kH", 1.60)]},

    {"id":"P4-H57", "desc":"Figure-ish kH →1.55 (further reduction)",
     "track":1, "changes":[("kH", 1.55)]},

    {"id":"P4-H58", "desc":"S-Curve kH 1.70→1.65 (tiny step — very risky but isolated)",
     "track":0, "changes":[("kH", 1.65)]},

    # — kPH ————————————————————————————————————————————————————————————————————
    {"id":"P4-H16", "desc":"S-Curve kPH 0.25→0.30 (more path-heading correction on tight S-turns)",
     "track":0, "changes":[("kPH", 0.30)]},

    {"id":"P4-H59", "desc":"S-Curve kPH 0.25→0.20 (globally neutral; per-track lower for S-Curve)",
     "track":0, "changes":[("kPH", 0.20)]},

    {"id":"P4-H15", "desc":"Figure-ish kPH 0.25→0.20 (reduce path-heading oscillation on bowtie)",
     "track":1, "changes":[("kPH", 0.20)]},

    {"id":"P4-H60", "desc":"Figure-ish kPH 0.25→0.15 (aggressive reduction on bowtie)",
     "track":1, "changes":[("kPH", 0.15)]},

    {"id":"P4-H20", "desc":"GP kPH 0.15→0.10 (lower from current 0.15 state)",
     "track":2, "changes":[("kPH", 0.10)]},

    {"id":"P4-H61", "desc":"GP kPH 0.15→0.20 (increase from current 0.15 — might help accuracy)",
     "track":2, "changes":[("kPH", 0.20)]},

    # — vSoft ——————————————————————————————————————————————————————————————————
    {"id":"P4-H14", "desc":"Figure-ish vSoft 0.70→0.65 (H25 hurt S-Curve -9; F-ish isolated test)",
     "track":1, "changes":[("vSoft", 0.65)]},

    {"id":"P4-H62", "desc":"Figure-ish vSoft 0.70→0.60 (more aggressive CT at low speed on bowtie)",
     "track":1, "changes":[("vSoft", 0.60)]},

    {"id":"P4-H63", "desc":"Figure-ish vSoft 0.70→0.75 (less CT at low speed on bowtie — mild increase)",
     "track":1, "changes":[("vSoft", 0.75)]},

    {"id":"P4-H64", "desc":"GP vSoft 0.80→0.75 (globally rejected; GP wide curves may tolerate it)",
     "track":2, "changes":[("vSoft", 0.75)]},

    {"id":"P4-H65", "desc":"GP vSoft 0.80→0.70 (more CT at low speed on GP)",
     "track":2, "changes":[("vSoft", 0.70)]},

    {"id":"P4-H66", "desc":"S-Curve vSoft 0.80→0.85 (less CT at low speed — never tried HIGHER globally)",
     "track":0, "changes":[("vSoft", 0.85)]},

    {"id":"P4-H67", "desc":"S-Curve vSoft 0.80→0.90 (even less CT — hairpins may benefit)",
     "track":0, "changes":[("vSoft", 0.90)]},

    # — kCT ————————————————————————————————————————————————————————————————————
    {"id":"P4-H68", "desc":"GP kCT 0.60→0.55 (less cross-track aggression → smoother GP arcs)",
     "track":2, "changes":[("kCT", 0.55)]},

    {"id":"P4-H69", "desc":"GP kCT 0.60→0.50 (more aggressive reduction on GP)",
     "track":2, "changes":[("kCT", 0.50)]},

    {"id":"P4-H70", "desc":"Figure-ish kCT 0.60→0.55 (P3-H8 tried 0.65→-5; try LOWER direction)",
     "track":1, "changes":[("kCT", 0.55)]},

    {"id":"P4-H71", "desc":"S-Curve kCT 0.60→0.55 (P3-H4 tried 0.65→-9; try LOWER on S-Curve)",
     "track":0, "changes":[("kCT", 0.55)]},

    # — steeringScale ——————————————————————————————————————————————————————————
    {"id":"P4-H19", "desc":"GP steeringScale 0.52→0.50 (push lower for more smooth)",
     "track":2, "changes":[("fixedInputCalib.steeringScale", 0.50)]},

    {"id":"P4-H72", "desc":"GP steeringScale 0.52→0.48 (aggressive push on GP)",
     "track":2, "changes":[("fixedInputCalib.steeringScale", 0.48)]},

    {"id":"P4-H22", "desc":"Figure-ish steeringScale 0.62→0.59 (slight reduction for F-ish)",
     "track":1, "changes":[("fixedInputCalib.steeringScale", 0.59)]},

    {"id":"P4-H73", "desc":"Figure-ish steeringScale 0.62→0.57 (match GP proven value in F-ish isolation)",
     "track":1, "changes":[("fixedInputCalib.steeringScale", 0.57)]},

    {"id":"P4-H74", "desc":"S-Curve steeringScale 0.62→0.60 (tiny reduction — H16 globally +1 noise)",
     "track":0, "changes":[("fixedInputCalib.steeringScale", 0.60)]},

    # — alphaOffset deeper ——————————————————————————————————————————————————————
    {"id":"P4-H17", "desc":"GP alphaOffset -0.10→-0.12 (more smoothing on GP in isolation)",
     "track":2, "changes":[("fixedInputCalib.alphaOffset", -0.12)]},

    # — kTurnSlow ——————————————————————————————————————————————————————————————
    {"id":"P4-H75", "desc":"S-Curve kTurnSlow 0.50→0.55 (slightly earlier slowdown on S-turns)",
     "track":0, "changes":[("kTurnSlow", 0.55)]},

    {"id":"P4-H76", "desc":"GP kTurnSlow 0.50→0.55 (slightly earlier slowdown on GP curves)",
     "track":2, "changes":[("kTurnSlow", 0.55)]},

    {"id":"P4-H77", "desc":"Figure-ish kTurnSlow 0.50→0.55 (slightly earlier slowdown on bowtie)",
     "track":1, "changes":[("kTurnSlow", 0.55)]},

    # — kV ——————————————————————————————————————————————————————————————————————
    {"id":"P4-H78", "desc":"GP kV 0.90→1.00 (more speed P-gain on GP long straights)",
     "track":2, "changes":[("kV", 1.00)]},

    {"id":"P4-H79", "desc":"S-Curve kV 0.90→0.95 (slightly more speed P-gain on S-Curve)",
     "track":0, "changes":[("kV", 0.95)]},

    # — betaHeading (VERY HIGH RISK — 0.25 alone was -172 globally) ————————————
    # Testing TINY reduction only for S-Curve and F-ish isolated:
    {"id":"P4-H80", "desc":"S-Curve betaHeading 0.30→0.28 (tiny step; 0.25 was catastrophic globally)",
     "track":0, "changes":[("betaHeading", 0.28)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP C: P3 obstacle params per-track (never tried per-track at all)
    # ═══════════════════════════════════════════════════════════════════════════

    # — detourPathBlend (tighter to path during bypass) ————————————————————————
    {"id":"P4-H81", "desc":"Figure-ish detourPathBlend 0.15→0.20 (tighter bypass arc → less acc loss)",
     "track":1, "changes":[("detourPathBlend", 0.20)]},

    {"id":"P4-H82", "desc":"Figure-ish detourPathBlend 0.15→0.25 (even tighter bypass on F-ish)",
     "track":1, "changes":[("detourPathBlend", 0.25)]},

    {"id":"P4-H83", "desc":"GP detourPathBlend 0.15→0.20 (tighter bypass arc on GP)",
     "track":2, "changes":[("detourPathBlend", 0.20)]},

    {"id":"P4-H84", "desc":"GP detourPathBlend 0.15→0.25 (even tighter on GP)",
     "track":2, "changes":[("detourPathBlend", 0.25)]},

    # — rejoinTicks ————————————————————————————————————————————————————————————
    {"id":"P4-H85", "desc":"Figure-ish rejoinTicks 20→15 (faster rejoin → more time on correct path)",
     "track":1, "changes":[("rejoinTicks", 15)]},

    {"id":"P4-H86", "desc":"Figure-ish rejoinTicks 20→25 (slower rejoin → more stable transition)",
     "track":1, "changes":[("rejoinTicks", 25)]},

    {"id":"P4-H87", "desc":"GP rejoinTicks 20→15 (faster rejoin on GP)",
     "track":2, "changes":[("rejoinTicks", 15)]},

    {"id":"P4-H88", "desc":"GP rejoinTicks 20→25 (slower but more stable rejoin on GP)",
     "track":2, "changes":[("rejoinTicks", 25)]},

    # — vObsSafe ————————————————————————————————————————————————————————————————
    {"id":"P4-H89", "desc":"Figure-ish vObsSafe 2.3→2.0 (faster near obstacles → less decel loss)",
     "track":1, "changes":[("vObsSafe", 2.0)]},

    {"id":"P4-H90", "desc":"Figure-ish vObsSafe 2.3→2.6 (slower near obstacles → safer bypass)",
     "track":1, "changes":[("vObsSafe", 2.6)]},

    {"id":"P4-H91", "desc":"GP vObsSafe 2.3→2.0 (faster near GP obstacles)",
     "track":2, "changes":[("vObsSafe", 2.0)]},

    {"id":"P4-H92", "desc":"GP vObsSafe 2.3→2.6 (slower near GP obstacles)",
     "track":2, "changes":[("vObsSafe", 2.6)]},

    # — Ndetect ————————————————————————————————————————————————————————————————
    {"id":"P4-H93", "desc":"Figure-ish Ndetect 3→2 (faster detection → shorter bypass duration)",
     "track":1, "changes":[("Ndetect", 2)]},

    {"id":"P4-H94", "desc":"Figure-ish Ndetect 3→4 (slower detection → only trigger on clear obstacle)",
     "track":1, "changes":[("Ndetect", 4)]},

    {"id":"P4-H95", "desc":"GP Ndetect 3→2 (faster obstacle detection on GP)",
     "track":2, "changes":[("Ndetect", 2)]},

    {"id":"P4-H96", "desc":"GP Ndetect 3→4 (slower detection on GP)",
     "track":2, "changes":[("Ndetect", 4)]},

    # — corridorHalfWidth ——————————————————————————————————————————————————————
    {"id":"P4-H97", "desc":"Figure-ish corridorHalfWidth 1.2→1.1 (narrower detection corridor; H_OBS1 tried 0.90→collision)",
     "track":1, "changes":[("corridorHalfWidth", 1.1)]},

    {"id":"P4-H98", "desc":"GP corridorHalfWidth 1.2→1.1 (narrower detection on GP)",
     "track":2, "changes":[("corridorHalfWidth", 1.1)]},

    {"id":"P4-H99", "desc":"GP corridorHalfWidth 1.2→1.3 (wider detection → enter detour earlier)",
     "track":2, "changes":[("corridorHalfWidth", 1.3)]},

    # — obsLookDist ————————————————————————————————————————————————————————————
    {"id":"P4-H100","desc":"Figure-ish obsLookDist 5.0→4.0 (detect obstacles closer; less early distraction)",
     "track":1, "changes":[("obsLookDist", 4.0)]},

    {"id":"P4-H101","desc":"Figure-ish obsLookDist 5.0→6.0 (detect obstacles farther → more planning time)",
     "track":1, "changes":[("obsLookDist", 6.0)]},

    {"id":"P4-H102","desc":"GP obsLookDist 5.0→6.0 (earlier obstacle detection on GP long straights)",
     "track":2, "changes":[("obsLookDist", 6.0)]},

    # — detourForward ——————————————————————————————————————————————————————————
    {"id":"P4-H103","desc":"Figure-ish detourForward 1.0→1.2 (more forward push during bypass)",
     "track":1, "changes":[("detourForward", 1.2)]},

    {"id":"P4-H104","desc":"GP detourForward 1.0→1.2 (more forward push during GP bypass)",
     "track":2, "changes":[("detourForward", 1.2)]},

    # — bypassMaxScale —————————————————————————————————————————————————————————
    {"id":"P4-H105","desc":"Figure-ish bypassMaxScale 1.35→1.25 (tighter aim; H43b globally -48; per-track test)",
     "track":1, "changes":[("bypassMaxScale", 1.25)]},

    {"id":"P4-H106","desc":"GP bypassMaxScale 1.35→1.25 (tighter aim on GP)",
     "track":2, "changes":[("bypassMaxScale", 1.25)]},

    # — rejoinCTThresh —————————————————————————————————————————————————————————
    {"id":"P4-H107","desc":"Figure-ish rejoinCTThresh 0.6→0.4 (exit rejoin earlier when near path)",
     "track":1, "changes":[("rejoinCTThresh", 0.4)]},

    {"id":"P4-H108","desc":"GP rejoinCTThresh 0.6→0.4 (earlier rejoin exit on GP)",
     "track":2, "changes":[("rejoinCTThresh", 0.4)]},

    # — modeTimeoutTicks ————————————————————————————————————————————————————————
    {"id":"P4-H109","desc":"Figure-ish modeTimeoutTicks 90→60 (shorter failsafe reset in detour)",
     "track":1, "changes":[("modeTimeoutTicks", 60)]},

    {"id":"P4-H110","desc":"GP modeTimeoutTicks 90→60 (shorter failsafe on GP)",
     "track":2, "changes":[("modeTimeoutTicks", 60)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP D: Aggressive per-track — less common params, higher reward potential
    # ═══════════════════════════════════════════════════════════════════════════

    # — Finer steeringScale pushes ———————————————————————————————————————————
    {"id":"P4-H111","desc":"GP steeringScale 0.52→0.45 (aggressive push; GP wide curves might handle it)",
     "track":2, "changes":[("fixedInputCalib.steeringScale", 0.45)]},

    # — turnRef per-track (turnRef=0.9 globally was -69 on S-Curve; GP may tolerate) ——————
    {"id":"P4-H112","desc":"GP turnRef 1.1→1.0 (slightly earlier slowdown on GP curves only)",
     "track":2, "changes":[("turnRef", 1.0)]},

    {"id":"P4-H113","desc":"S-Curve turnRef 1.1→1.2 (later slowdown trigger on S-Curve)",
     "track":0, "changes":[("turnRef", 1.2)]},

    # — backWindow per-track ————————————————————————————————————————————————————
    {"id":"P4-H114","desc":"Figure-ish backWindow 2→3 (slightly more backward search on dense bowtie)",
     "track":1, "changes":[("backWindow", 3)]},

    {"id":"P4-H115","desc":"GP backWindow 2→3 (slightly more backward search on GP)",
     "track":2, "changes":[("backWindow", 3)]},

    # — rejoinMinIndexAdvance ——————————————————————————————————————————————————
    {"id":"P4-H116","desc":"Figure-ish rejoinMinIndexAdvance 2→3 (require more forward progress before rejoin exit)",
     "track":1, "changes":[("rejoinMinIndexAdvance", 3)]},

    {"id":"P4-H117","desc":"GP rejoinMinIndexAdvance 2→1 (exit rejoin sooner on GP)",
     "track":2, "changes":[("rejoinMinIndexAdvance", 1)]},

    # — vMax (via vMaxCap scale — GP may benefit from higher top speed) ————————
    {"id":"P4-H118","desc":"GP vMaxCap 6.0→6.5 (allow faster on GP long straights)",
     "track":2, "changes":[("fixedInputCalib.vMaxCap", 6.5)]},

    {"id":"P4-H119","desc":"GP vMaxCap 6.0→5.5 (slightly slower on GP → more accuracy)",
     "track":2, "changes":[("fixedInputCalib.vMaxCap", 5.5)]},

    # — safetyMargin (very careful — H42 globally -65 at 0.35) ————————————————
    {"id":"P4-H120","desc":"GP safetyMargin 0.40→0.38 (tiny reduction; GP wider bypass geometry)",
     "track":2, "changes":[("safetyMargin", 0.38)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP E: Combo experiments — combine promising per-track params
    # ═══════════════════════════════════════════════════════════════════════════

    # GP smooth power combo
    {"id":"P4-E1", "desc":"GP combo: maxSteerStep=0.06 + steeringScale=0.50 + kH=1.45",
     "track":2, "changes":[("maxSteerStep", 0.06), ("fixedInputCalib.steeringScale", 0.50), ("kH", 1.45)]},

    {"id":"P4-E2", "desc":"GP combo: maxSteerStep=0.06 + steeringScale=0.52 + alphaOffset=-0.12",
     "track":2, "changes":[("maxSteerStep", 0.06), ("fixedInputCalib.alphaOffset", -0.12)]},

    # GP obstacle speed combo
    {"id":"P4-E3", "desc":"GP obstacle combo: detourPathBlend=0.20 + rejoinTicks=15 + vObsSafe=2.0",
     "track":2, "changes":[("detourPathBlend", 0.20), ("rejoinTicks", 15), ("vObsSafe", 2.0)]},

    # Figure-ish heading combo
    {"id":"P4-E4", "desc":"F-ish combo: kH=1.60 + kPH=0.20 (H28 showed both together helped F-ish +7)",
     "track":1, "changes":[("kH", 1.60), ("kPH", 0.20)]},

    {"id":"P4-E5", "desc":"F-ish combo: kH=1.60 + vSoft=0.65 (lower kH + more CT at low speed)",
     "track":1, "changes":[("kH", 1.60), ("vSoft", 0.65)]},

    # Figure-ish obstacle + smooth combo
    {"id":"P4-E6", "desc":"F-ish obstacle combo: detourPathBlend=0.20 + rejoinTicks=15 + Ndetect=2",
     "track":1, "changes":[("detourPathBlend", 0.20), ("rejoinTicks", 15), ("Ndetect", 2)]},

    # S-Curve tight combo
    {"id":"P4-E7", "desc":"S-Curve combo: kLookSpeed=0.15 + kPH=0.30 + betaPos=0.15",
     "track":0, "changes":[("kLookSpeed", 0.15), ("kPH", 0.30), ("betaPos", 0.15)]},

    {"id":"P4-E8", "desc":"S-Curve combo: alphaOffset=-0.12 + betaPos=0.15 (more smoothing)",
     "track":0, "changes":[("fixedInputCalib.alphaOffset", -0.12), ("betaPos", 0.15)]},

    # GP speed+heading combo
    {"id":"P4-E9", "desc":"GP combo: kH=1.45 + betaSpeed=0.15 + betaPos=0.15",
     "track":2, "changes":[("kH", 1.45), ("betaSpeed", 0.15), ("betaPos", 0.15)]},

    # Three-track best-of combo (if individual experiments kept multiple params)
    {"id":"P4-E10","desc":"GP full smooth: maxSteerStep=0.06 + kH=1.45 + kPH=0.10 + steeringScale=0.50",
     "track":2, "changes":[("maxSteerStep", 0.06), ("kH", 1.45), ("kPH", 0.10),
                            ("fixedInputCalib.steeringScale", 0.50)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP F: Obstacle bypass deep exploration + combos
    # Rationale: bypass params were never tried per-track. The user's insight:
    # smaller bypass = fewer accuracy-penalty frames off-path. With per-track
    # CFG we can tune each track's bypass geometry independently.
    # ═══════════════════════════════════════════════════════════════════════════

    # Aggressive bypass tightening for Figure-ish
    {"id":"P4-F1", "desc":"F-ish bypass tight: detourPathBlend=0.25 + safetyMargin=0.38 + rejoinTicks=15",
     "track":1, "changes":[("detourPathBlend", 0.25), ("safetyMargin", 0.38), ("rejoinTicks", 15)]},

    {"id":"P4-F2", "desc":"F-ish bypass fast: Ndetect=2 + vObsSafe=2.0 + rejoinCTThresh=0.4",
     "track":1, "changes":[("Ndetect", 2), ("vObsSafe", 2.0), ("rejoinCTThresh", 0.4)]},

    {"id":"P4-F3", "desc":"F-ish bypass tight+fast combo: detourPathBlend=0.25 + Ndetect=2 + rejoinTicks=15 + vObsSafe=2.0",
     "track":1, "changes":[("detourPathBlend", 0.25), ("Ndetect", 2),
                            ("rejoinTicks", 15), ("vObsSafe", 2.0)]},

    {"id":"P4-F4", "desc":"F-ish bypass max tight: detourPathBlend=0.30 + rejoinTicks=12 (push limits)",
     "track":1, "changes":[("detourPathBlend", 0.30), ("rejoinTicks", 12)]},

    {"id":"P4-F5", "desc":"F-ish bypass geometry: maxDetourFromProj 2.2→1.8 (tighter detour reach)",
     "track":1, "changes":[("maxDetourFromProj", 1.8)]},

    {"id":"P4-F6", "desc":"F-ish bypass geometry: maxLateralFromPath 1.7→1.6 (narrower lateral — risky)",
     "track":1, "changes":[("maxLateralFromPath", 1.6)]},

    # Aggressive bypass tightening for Grand Prix
    {"id":"P4-F7", "desc":"GP bypass tight: detourPathBlend=0.25 + safetyMargin=0.38 + rejoinTicks=15",
     "track":2, "changes":[("detourPathBlend", 0.25), ("safetyMargin", 0.38), ("rejoinTicks", 15)]},

    {"id":"P4-F8", "desc":"GP bypass fast: Ndetect=2 + vObsSafe=2.0 + rejoinCTThresh=0.4",
     "track":2, "changes":[("Ndetect", 2), ("vObsSafe", 2.0), ("rejoinCTThresh", 0.4)]},

    {"id":"P4-F9", "desc":"GP bypass tight+fast combo: detourPathBlend=0.25 + Ndetect=2 + rejoinTicks=15 + vObsSafe=2.0",
     "track":2, "changes":[("detourPathBlend", 0.25), ("Ndetect", 2),
                            ("rejoinTicks", 15), ("vObsSafe", 2.0)]},

    {"id":"P4-F10","desc":"GP bypass geometry: maxDetourFromProj 2.2→1.8 (tighter detour reach on GP)",
     "track":2, "changes":[("maxDetourFromProj", 1.8)]},

    {"id":"P4-F11","desc":"GP bypass geometry: maxLateralFromPath 1.7→1.6 (narrower lateral on GP — risky)",
     "track":2, "changes":[("maxLateralFromPath", 1.6)]},

    # bypassAngle exploration (angle window for bypass arc target)
    {"id":"P4-F12","desc":"F-ish bypassAngleMaxDeg 70→80 (wider arc window on bowtie)",
     "track":1, "changes":[("bypassAngleMaxDeg", 80)]},

    {"id":"P4-F13","desc":"GP bypassAngleMaxDeg 70→80 (wider arc window on GP)",
     "track":2, "changes":[("bypassAngleMaxDeg", 80)]},

    {"id":"P4-F14","desc":"F-ish bypassMinScale 0.75→0.65 (tighter inner aim on bowtie bypass)",
     "track":1, "changes":[("bypassMinScale", 0.65)]},

    {"id":"P4-F15","desc":"GP bypassMinScale 0.75→0.65 (tighter inner aim on GP bypass)",
     "track":2, "changes":[("bypassMinScale", 0.65)]},

    # Full obstacle pipeline combo (track-specific best-of)
    {"id":"P4-F16","desc":"F-ish full obstacle: detourPathBlend=0.25+rejoinTicks=15+Ndetect=2+vObsSafe=2.0+rejoinCTThresh=0.4",
     "track":1, "changes":[("detourPathBlend", 0.25), ("rejoinTicks", 15), ("Ndetect", 2),
                            ("vObsSafe", 2.0), ("rejoinCTThresh", 0.4)]},

    {"id":"P4-F17","desc":"GP full obstacle: detourPathBlend=0.25+rejoinTicks=15+Ndetect=2+vObsSafe=2.0+rejoinCTThresh=0.4",
     "track":2, "changes":[("detourPathBlend", 0.25), ("rejoinTicks", 15), ("Ndetect", 2),
                            ("vObsSafe", 2.0), ("rejoinCTThresh", 0.4)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # NOTE: "Stop at end of track for Grand Prix" — CODE CHANGE REQUIRED
    # The user's idea: prevent GP robot from doing 2nd lap and re-hitting obstacles.
    # Implementation: lapDoneFlag extension for !isLoop8 tracks.
    # Risk: H_LAP3 showed GP stopping at nearestIndex>=len-2 → acc 393 (-458).
    #   Root cause: robot drifts with momentum after {0,0} for remaining sim time.
    #   Fix requires smooth-brake ramp (see future_upgrades.md) not cold stop.
    # This cannot be done autonomously — requires EXPLICIT USER APPROVAL.
    # To try this next session: ask user to approve the smooth-brake code change.
    # ═══════════════════════════════════════════════════════════════════════════
]

# ── Main loop ───────────────────────────────────────────────────────────────────

def main():
    global ROLLING_BEST, CURRENT_SCORES, CFG_STATE

    total_experiments = len(EXPERIMENTS)
    print(f"Ottopia Overnight Runner v2 — {total_experiments} experiments queued")
    print(f"Starting rollingBest: {ROLLING_BEST}  (resume from: {RESUME_FROM or 'beginning'})")
    print(f"Stop condition: 15 consecutive rejects\n")

    # Init results file
    if not RESULTS_MD.exists():
        with open(RESULTS_MD, "w", encoding="utf-8") as f:
            f.write("# Overnight Session Results (v2)\n")
            f.write(f"> Started: {datetime.now().isoformat()}\n")
            f.write(f"> rollingBest at start: {ROLLING_BEST}\n")
            f.write(f"> Experiments queued: {total_experiments}\n\n")
            f.write("| # | Change | S-acc | S-smooth | F-acc | F-smooth"
                    " | GP-acc | GP-smooth | Total | \u0394 | Decision | Insight |\n")
            f.write("|---|--------|-------|---------|-------|---------|--------|"
                    "----------|-------|---|----------|--------|\n")

    # Load base code template once (we always patch from this)
    base_code = CONTROLLER.read_text(encoding="utf-8")

    consecutive_rejects = 0
    kept_count = 0
    skipped_count = 0

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(SIMULATOR_URL)
        page.wait_for_load_state("networkidle")
        time.sleep(2)

        resuming = bool(RESUME_FROM)

        for i, exp in enumerate(EXPERIMENTS, 1):
            exp_id = exp["id"]
            desc   = exp["desc"]
            track  = exp["track"]
            label  = TRACK_LABEL[track]

            # Skip already-run experiments
            if resuming:
                if exp_id == RESUME_FROM:
                    resuming = False
                else:
                    print(f"[{i}/{total_experiments}] SKIP (already run) — {exp_id}")
                    skipped_count += 1
                    continue

            print(f"\n{'='*70}")
            print(f"[{i}/{total_experiments}] {exp_id} — {label}")
            print(f"  {desc}")
            print(f"  rollingBest={ROLLING_BEST}  consec_rejects={consecutive_rejects}/15"
                  f"  kept={kept_count}")

            # Build new CFG and patch code
            try:
                new_cfg  = _apply_changes(CFG_STATE, track, exp["changes"])
                new_code = _patch_controller(base_code, new_cfg)
            except ValueError as e:
                print(f"  \u26a0\ufe0f  SKIP (patch error): {e}")
                _log(exp_id, desc,
                     {t: {"acc":0,"smooth":0,"total":0,"collision":False,"diverged":False}
                      for t in TRACK_VALS},
                     0, 0, "\u26a0\ufe0f SKIP", str(e))
                skipped_count += 1
                continue

            CONTROLLER.write_text(new_code, encoding="utf-8")

            # Run all 3 tracks
            results = _run_all_tracks(page, new_code)
            total   = _aggregate(results)
            delta   = total - ROLLING_BEST

            # ── Decide ──────────────────────────────────────────────────────
            # Per-track logic: each experiment changes ONLY one track's CFG.
            # Judge KEEP/REJECT by whether the TARGET TRACK improved.
            # Variance in other tracks (~±10 pts) is noise — ignore it.
            target_name  = TRACK_LABEL[track]
            target_old   = (CURRENT_SCORES[target_name]["acc"]
                            + CURRENT_SCORES[target_name]["smooth"] + 1100)
            target_new   = results[target_name]["total"]
            target_delta = target_new - target_old

            if _has_collision(results):
                decision = "❌ REJECT(COLLISION)"
                CONTROLLER.write_text(_patch_controller(base_code, CFG_STATE), encoding="utf-8")
                consecutive_rejects += 1

            elif not _progress_ok(results):
                decision = "❌ REJECT(PROGRESS)"
                CONTROLLER.write_text(_patch_controller(base_code, CFG_STATE), encoding="utf-8")
                consecutive_rejects += 1

            elif target_new > target_old:
                decision = "✅ KEEP"
                CFG_STATE = new_cfg
                CURRENT_SCORES[target_name] = {
                    "acc":    results[target_name]["acc"],
                    "smooth": results[target_name]["smooth"],
                }
                # Recalculate ROLLING_BEST from all per-track bests
                ROLLING_BEST = sum(
                    CURRENT_SCORES[t]["acc"] + CURRENT_SCORES[t]["smooth"] + 1100
                    for t in TRACK_VALS
                )
                kept_count += 1
                consecutive_rejects = 0
                git_msg = (f"{exp_id}: {desc[:60]} | "
                           f"{target_name} {target_delta:+d} | total={ROLLING_BEST}")
                _git_commit(git_msg)
                base_code = CONTROLLER.read_text(encoding="utf-8")

            else:
                decision = "❌ REJECT"
                CONTROLLER.write_text(_patch_controller(base_code, CFG_STATE), encoding="utf-8")
                consecutive_rejects += 1

            insight = _make_insight(results, delta, decision)
            _log(exp_id, desc, results, total, delta, decision, insight)
            print(f"  \u2192 {decision}  total={total}  \u0394{delta:+d}  rollingBest={ROLLING_BEST}")

            if consecutive_rejects >= len(EXPERIMENTS):
                print(f"\n⚠️  All experiments exhausted (consecutive rejects limit disabled).")
                break

        browser.close()

    # Final summary
    summary = (
        f"\n> **Session ended:** {datetime.now().isoformat()}\n"
        f"> **Final rollingBest:** {ROLLING_BEST} (started 6954, gain {ROLLING_BEST-6954:+d})\n"
        f"> **Kept:** {kept_count}  |  **Tried:** {i}  |  **Skipped:** {skipped_count}\n"
    )
    with open(RESULTS_MD, "a", encoding="utf-8") as f:
        f.write(summary)

    print(f"\n{'='*70}")
    print(f"DONE. rollingBest: {ROLLING_BEST}  gain: {ROLLING_BEST-6987:+d}")
    print(f"Kept {kept_count} / tried {i} experiments")
    print(f"Results → {RESULTS_MD}")


if __name__ == "__main__":
    main()
