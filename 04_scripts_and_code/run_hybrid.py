"""
Hybrid controller experiment runner for the Ottopia robot-path-tracker challenge.

Architecture 4 — Hybrid: PID+FF feeds a steering suggestion → MPC searches
in [suggestion ± mpcFFSampleRange], combining the best of Architecture 2
(PID+FF) and Architecture 3 (MPC) into a single narrowed search.

⛔  CURRENTLY BLOCKED — see HYBRID_BLOCKED flag below.

Hybrid tuning parameters depend on results from:
  - run_pidff.py  (Architecture 2) → best kIH, kFF, ffLookaheadDist per track
  - run_mpc.py    (Architecture 3) → best mpcTurnRate, cost weights per track

Baseline (7040, Overnight 2.0 complete, 2026-04-08):
  S-Curve:    878+700+371+400 = 2349
  Figure-ish: 869+700+377+400 = 2346
  Grand Prix: 869+700+376+400 = 2345
  TOTAL = 7040

Usage (once unblocked):
    cd homework/ottopia
    python run_hybrid.py
"""

import sys
import copy
import json
import time
import subprocess
from pathlib import Path
from datetime import datetime
from playwright.sync_api import sync_playwright

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# ── Block flag — set False only after run_pidff.py + run_mpc.py are complete ──
HYBRID_BLOCKED = True  # set False after Arch2+3 results are available

BASE          = Path(__file__).parent
CONTROLLER    = BASE / "agent_controller_hybrid.js"
RESULTS_MD    = BASE / "run_hybrid_results.md"
RESULTS_JSON  = BASE / "run_hybrid_results.json"
SIMULATOR_URL = "https://ottopia-tech.github.io/robot-path-tracker-challenge/"

SMOKE_ONLY  = True   # set False after smoke passes
RESUME_FROM = None

TRACK_VALS  = {"S-Curve": "0", "Figure-ish": "1", "Grand Prix": "2"}
TRACK_LABEL = {0: "S-Curve", 1: "Figure-ish", 2: "Grand Prix"}

# ── Baseline after Q series complete (2026-04-08, Q3+Q11+Q19 KEEPs) ───────────
# S-Curve:    878+700+371+400 = 2349  (unchanged)
# Figure-ish: 869+700+377+400 = 2346  ← Overnight 2.0 KEEPs
# Grand Prix: 869+700+376+400 = 2345  ← Overnight 2.0 KEEPs
# TOTAL = 7040
ROLLING_BEST = 7040

CURRENT_SCORES = {
    "S-Curve":    {"acc": 878, "smooth": 371},
    "Figure-ish": {"acc": 869, "smooth": 377},
    "Grand Prix":  {"acc": 869, "smooth": 376},
}

# ── Final CFG_STATE — Overnight 2.0 (collision-clean, 7040 baseline) ──────────
CFG_STATE = {
    0: {  # S-Curve
        "fixedInputCalib": {"alphaOffset": -0.10, "vMaxCap": 5.0},
        "kV": 1.00,
        "maxSteerStep": 0.06,
        "kH": 1.60,
        "kPH": 0.15,
        "kTurnSlow": 0.55,
        "throttleAlpha": 0.75,
        "betaHeading": 0.25,
    },
    1: {  # Figure-ish
        "fixedInputCalib": {"vMaxCap": 6.0},
        "vSoft": 0.65,
        "endApproachDist": 4.0,
        "endStopDist": 1.5,
        "endArmTicks": 2,
        "betaSpeed": 0.10,
        "kH": 1.25,
        "kPH": 0.06,
        "steeringScale": 0.57,
        "kTurnSlow": 0.60,
        "Ndetect": 2,
        "bypassMinScale": 0.65,
        "detourPathBlend": 0.15,
        "kCT": 0.50,
    },
    2: {  # Grand Prix
        "kH": 1.45,
        "kPH": 0.05,
        "betaHeading": 0.25,
        "Ndetect": 2,
        "fixedInputCalib": {"steeringScale": 0.50, "alphaOffset": -0.10, "lookaheadScale": 0.95, "vMaxCap": 5.5},
    },
}

# ── JS serialization ───────────────────────────────────────────────────────────

def _fmt(v):
    if isinstance(v, bool):  return "true" if v else "false"
    if isinstance(v, float): return f"{v:.2f}"
    return str(v)

def _serialize_overrides(cfg):
    lines = [
        "// Per-track parameter overrides derived from experiment history.",
        "// trackId: 0=S-Curve, 1=Figure-ish, 2=Grand Prix, -1/unknown → fallback to CFG_UNIVERSAL_BEST",
        "const CFG_TRACK_OVERRIDES = {",
    ]
    for tid in sorted(cfg.keys()):
        p     = cfg[tid]
        label = TRACK_LABEL.get(tid, f"Track {tid}")
        top   = {k: v for k, v in p.items() if k != "fixedInputCalib"}
        fic   = p.get("fixedInputCalib")
        if not top and fic:
            inner = ", ".join(f"{k}: {_fmt(v)}" for k, v in fic.items())
            lines.append(f"  {tid}: {{ fixedInputCalib: {{ {inner} }} }}, // {label}")
        else:
            lines.append(f"  {tid}: {{  // {label}")
            for k, v in top.items():
                lines.append(f"    {k}: {_fmt(v)},")
            if fic:
                inner = ", ".join(f"{k}: {_fmt(v)}" for k, v in fic.items())
                lines.append(f"    fixedInputCalib: {{ {inner} }},")
            lines.append("  },")
    lines.append("};")
    return "\n".join(lines)

_BLOCK_START = "// Per-track parameter overrides derived from experiment history."
_BLOCK_END   = "};\n\n// Merge CFG_UNIVERSAL_BEST"

def _patch_controller(base_code, cfg):
    s = base_code.find(_BLOCK_START)
    if s == -1: raise ValueError("CFG block start not found")
    e = base_code.find(_BLOCK_END, s)
    if e == -1: raise ValueError("CFG block end not found")
    return base_code[:s] + _serialize_overrides(cfg) + "\n" + base_code[e+3:]

def _apply_changes(cfg, track_id, changes):
    new = copy.deepcopy(cfg)
    if track_id not in new: new[track_id] = {}
    for key, value in changes:
        if "." in key:
            obj, sub = key.split(".", 1)
            new[track_id].setdefault(obj, {})[sub] = value
        else:
            new[track_id][key] = value
    return new

# ── Simulator helpers ──────────────────────────────────────────────────────────

def _inject_and_run(page, code, track_val, track_name):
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
    time.sleep(0.5)
    page.evaluate("() => document.getElementById('startRunBtn').click()")
    for _ in range(38):
        time.sleep(3)
        if page.evaluate("() => document.getElementById('startRunBtn').textContent.includes('►')"):
            break
    time.sleep(0.5)
    r = page.evaluate("""() => {
        const vals = Array.from(document.querySelectorAll('.rr-val')).map(e => parseInt(e.textContent) || 0);
        const txt = (document.querySelector('.result-summary') || {}).textContent || '';
        const pageText = document.body.innerText || '';
        const collision = txt.includes('collision') || pageText.includes('COLLISION') || vals.length > 4;
        return { acc:vals[0], prog:vals[1], smooth:vals[2], bonus:vals[3],
                 total:vals.reduce((a,b)=>a+b,0),
                 collision: collision, diverged:txt.includes('divergence') };
    }""")
    r["track"] = track_name
    return r

def _run_all_tracks(page, code):
    results = {}
    for name, val in TRACK_VALS.items():
        print(f"    {name:<14}", end=" ", flush=True)
        r = _inject_and_run(page, code, val, name)
        if r.get("acc") is None:
            print("⚠️  retry...", end=" ", flush=True)
            time.sleep(3)
            r = _inject_and_run(page, code, val, name)
        if r["collision"]:
            print("💥COLLISION")
        elif r["diverged"]:
            print("💥DIVERGED")
        elif r.get("acc") is None:
            print("❌ SCORE READ FAILED")
            r = {"acc": 0, "smooth": 0, "prog": 0, "bonus": 0, "total": 0,
                 "collision": False, "diverged": True, "track": name}
        else:
            r["total"] = r["acc"] + r.get("prog", 0) + r["smooth"] + r.get("bonus", 0)
            print(f"acc={r['acc']} sm={r['smooth']} total={r['total']}")
        results[name] = r
    return results

def _aggregate(results):     return sum(r["total"] for r in results.values())
def _has_collision(results): return any(r["collision"] or r["diverged"] for r in results.values())
def _progress_ok(results): return all(r.get("prog", 0) >= 700 and r.get("bonus", 0) >= 400 for r in results.values())

def _log(exp_id, desc, results, total, delta, decision, insight):
    s = results.get("S-Curve",    {"acc":0,"smooth":0})
    f = results.get("Figure-ish", {"acc":0,"smooth":0})
    g = results.get("Grand Prix",  {"acc":0,"smooth":0})
    row = (f"| {exp_id} | {desc} | {s['acc']} | {s['smooth']} | "
           f"{f['acc']} | {f['smooth']} | {g['acc']} | {g['smooth']} | "
           f"{total} | {delta:+d} | {decision} | {insight} |")
    with open(RESULTS_MD, "a", encoding="utf-8") as fh: fh.write(row + "\n")
    with open(RESULTS_JSON, "a", encoding="utf-8") as fh:
        fh.write(json.dumps({"id":exp_id,"desc":desc,"results":results,
                              "total":total,"delta":delta,"decision":decision}) + "\n")

def _make_insight(results, delta, decision):
    parts = []
    for name, r in results.items():
        old = CURRENT_SCORES.get(name, {"acc":0,"smooth":0})
        da, ds = r["acc"]-old["acc"], r["smooth"]-old["smooth"]
        if da != 0 or ds != 0:
            parts.append(f"{name}: acc{da:+d} sm{ds:+d}")
    return f"Δ{delta:+d}. " + ("; ".join(parts) if parts else "no component change")

def _git_commit(msg):
    try:
        subprocess.run(["git","add",str(CONTROLLER)], cwd=BASE, check=True, capture_output=True)
        subprocess.run(["git","commit","-m",msg,
                        "--trailer","Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"],
                       cwd=BASE, check=True, capture_output=True)
        print(f"  📝 git: {msg[:70]}")
    except Exception as e:
        print(f"  ⚠️ git failed: {e}")

# ═══════════════════════════════════════════════════════════════════════════
# HYBRID SMOKE EXPERIMENTS — NOT RUN YET
# Before running, update the placeholder values below with actual winners:
#   kIH: best value from run_pidff.py Group A results
#   kFF: best value from run_pidff.py Group B results
#   mpcTurnRate: best value from run_mpc.py Group A results
#   mpcFFSampleRange: start conservative (0.3), tighten if MPC helps
# ═══════════════════════════════════════════════════════════════════════════
SMOKE_EXPERIMENTS = [
    # Step 1: Enable PID+FF part only (same as best from run_pidff, no MPC yet)
    {"id":"HYB-S1","desc":"F-ish PID+FF part only: kIH=0.05+kFF=0.25 (verify Arch2 params transfer to Hybrid)",
     "track":1,"changes":[("kIH",0.05),("kFF",0.25)]},

    # Step 2: Enable MPC part only (verify Arch3 mpcTurnRate transfers)
    {"id":"HYB-S2","desc":"F-ish MPC part only: useMPC=True+mpcTurnRate=0.50 (verify Arch3 params transfer)",
     "track":1,"changes":[("useMPC",True),("mpcTurnRate",0.50)]},

    # Step 3: Both enabled with conservative params
    {"id":"HYB-S3","desc":"F-ish Full hybrid: kIH=0.05+kFF=0.25+useMPC=True+mpcTurnRate=0.50 (all enabled, conservative)",
     "track":1,"changes":[("kIH",0.05),("kFF",0.25),("useMPC",True),("mpcTurnRate",0.50)]},

    # Step 4: mpcFFSampleRange — does narrowing MPC search help?
    {"id":"HYB-S4","desc":"F-ish mpcFFSampleRange=0.2 (tighter MPC search around PID+FF suggestion)",
     "track":1,"changes":[("kIH",0.05),("kFF",0.25),("useMPC",True),("mpcTurnRate",0.50),("mpcFFSampleRange",0.20)]},

    # Step 5: Cross-apply to GP
    {"id":"HYB-S5","desc":"GP Full hybrid: kIH=0.05+kFF=0.25+useMPC=True+mpcTurnRate=0.50",
     "track":2,"changes":[("kIH",0.05),("kFF",0.25),("useMPC",True),("mpcTurnRate",0.50)]},
]

# ═══════════════════════════════════════════════════════════════════════════
# FULL HYBRID EXPERIMENTS — TO BE DESIGNED AFTER SMOKE RESULTS
# Required inputs before designing:
#   - Best kIH from run_pidff.py (Group A winner)
#   - Best kFF from run_pidff.py (Group B winner)
#   - Best ffLookaheadDist from run_pidff.py (Group C winner)
#   - Best mpcTurnRate from run_mpc.py (Group A winner)
#   - Best cost weights from run_mpc.py (Groups D/E/F winners)
# Design groups:
#   Group A: mpcFFSampleRange sweep [0.15, 0.20, 0.25, 0.30, 0.35, 0.40]
#   Group B: kIH refinement with MPC active (may differ from standalone PID+FF)
#   Group C: kFF refinement with MPC active
#   Group D: mpcTurnRate refinement with PID+FF suggestion
#   Group E: All-best combos per track
# Expected size: 40-60 experiments
# ═══════════════════════════════════════════════════════════════════════════
FULL_EXPERIMENTS = []

# ── Main loop ──────────────────────────────────────────────────────────────────

def main():
    global ROLLING_BEST, CURRENT_SCORES, CFG_STATE

    if HYBRID_BLOCKED:
        print("=" * 60)
        print("⛔  HYBRID RUNNER IS BLOCKED")
        print("=" * 60)
        print()
        print("Hybrid tuning depends on results from:")
        print("  1. run_pidff.py  → best kIH, kFF, ffLookaheadDist per track")
        print("  2. run_mpc.py    → best mpcTurnRate, cost weights per track")
        print()
        print("Steps to unblock:")
        print("  1. Run smoke batches: python run_pidff.py && python run_mpc.py")
        print("  2. Run full batches (set SMOKE_ONLY=False in each)")
        print("  3. Update SMOKE_EXPERIMENTS placeholders with winners")
        print("  4. Update FULL_EXPERIMENTS design with best params")
        print("  5. Set HYBRID_BLOCKED = False")
        print()
        print("Current placeholder params in SMOKE_EXPERIMENTS:")
        print("  kIH=0.05 (placeholder — use best from run_pidff Group A)")
        print("  kFF=0.25 (placeholder — use best from run_pidff Group B)")
        print("  mpcTurnRate=0.50 (placeholder — use best from run_mpc Group A)")
        return 1

    experiments = SMOKE_EXPERIMENTS if SMOKE_ONLY else FULL_EXPERIMENTS
    total = len(experiments)
    start_best = ROLLING_BEST

    batch_label = "SMOKE" if SMOKE_ONLY else "FULL"
    print(f"\nOttopia Hybrid Runner — {batch_label} batch — {total} experiments")
    print(f"Baseline: rollingBest={ROLLING_BEST}")
    print(f"  S-Curve:    acc={CURRENT_SCORES['S-Curve']['acc']} sm={CURRENT_SCORES['S-Curve']['smooth']}")
    print(f"  Figure-ish: acc={CURRENT_SCORES['Figure-ish']['acc']} sm={CURRENT_SCORES['Figure-ish']['smooth']}")
    print(f"  Grand Prix: acc={CURRENT_SCORES['Grand Prix']['acc']} sm={CURRENT_SCORES['Grand Prix']['smooth']}")
    print(f"No early-stop — running ALL {total} experiments\n")

    if not RESULTS_MD.exists():
        with open(RESULTS_MD, "w", encoding="utf-8") as f:
            f.write("# Hybrid Controller Results\n")
            f.write(f"> Started: {datetime.now().isoformat()}\n")
            f.write(f"> rollingBest at start: {ROLLING_BEST}\n")
            f.write(f"> Batch: {batch_label} ({total} experiments)\n\n")
            f.write("| # | Change | S-acc | S-sm | F-acc | F-sm | GP-acc | GP-sm | Total | Δ | Decision | Insight |\n")
            f.write("|---|--------|-------|------|-------|------|--------|-------|-------|---|----------|--------|\n")

    base_code = CONTROLLER.read_text(encoding="utf-8")
    consec_rejects = 0
    kept_count = 0

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(SIMULATOR_URL)
        page.wait_for_load_state("networkidle")
        time.sleep(2)

        resuming = bool(RESUME_FROM)

        for i, exp in enumerate(experiments, 1):
            exp_id = exp["id"]
            desc   = exp["desc"]
            track  = exp["track"]
            label  = TRACK_LABEL[track]

            # Resume support — skip experiments before RESUME_FROM
            if resuming:
                if exp_id == RESUME_FROM:
                    resuming = False
                else:
                    print(f"[{i}/{total}] SKIP (already run) — {exp_id}")
                    continue

            print(f"\n{'='*70}")
            print(f"[{i}/{total}] {exp_id} — {label}")
            print(f"  {desc}")
            print(f"  rollingBest={ROLLING_BEST}  consec_rejects={consec_rejects}  kept={kept_count}")

            try:
                new_cfg  = _apply_changes(CFG_STATE, track, exp["changes"])
                new_code = _patch_controller(base_code, new_cfg)
            except ValueError as e:
                print(f"  ⚠️  SKIP: {e}")
                _log(exp_id, desc,
                     {t: {"acc":0,"smooth":0,"total":0,"collision":False,"diverged":False}
                      for t in TRACK_VALS}, 0, 0, "⚠️ SKIP", str(e))
                continue

            CONTROLLER.write_text(new_code, encoding="utf-8")
            results = _run_all_tracks(page, new_code)
            total_score = _aggregate(results)
            delta = total_score - ROLLING_BEST

            target_name = TRACK_LABEL[track]
            target_old  = (CURRENT_SCORES[target_name]["acc"]
                           + CURRENT_SCORES[target_name]["smooth"] + 1100)
            target_new  = results[target_name]["total"]

            if _has_collision(results):
                decision = "❌ REJECT(COLLISION)"
                CONTROLLER.write_text(_patch_controller(base_code, CFG_STATE), encoding="utf-8")
                consec_rejects += 1
            elif not _progress_ok(results):
                decision = "❌ REJECT(PROGRESS)"
                CONTROLLER.write_text(_patch_controller(base_code, CFG_STATE), encoding="utf-8")
                consec_rejects += 1
            elif target_new > target_old:
                decision = "✅ KEEP"
                CFG_STATE = new_cfg
                CURRENT_SCORES[target_name] = {
                    "acc":    results[target_name]["acc"],
                    "smooth": results[target_name]["smooth"],
                }
                ROLLING_BEST = sum(
                    CURRENT_SCORES[t]["acc"] + CURRENT_SCORES[t]["smooth"] + 1100
                    for t in TRACK_VALS
                )
                kept_count += 1
                consec_rejects = 0
                _git_commit(f"[HYBRID] {exp_id}: {desc[:60]} | {target_name} {target_new-target_old:+d} | total={ROLLING_BEST}")
                base_code = CONTROLLER.read_text(encoding="utf-8")
            else:
                decision = "❌ REJECT"
                CONTROLLER.write_text(_patch_controller(base_code, CFG_STATE), encoding="utf-8")
                consec_rejects += 1

            insight = _make_insight(results, delta, decision)
            _log(exp_id, desc, results, total_score, delta, decision, insight)
            print(f"  → {decision}  total={total_score}  Δ{delta:+d}  rollingBest={ROLLING_BEST}")

        browser.close()

    summary = (
        f"\n> **Session ended:** {datetime.now().isoformat()}\n"
        f"> **Final rollingBest:** {ROLLING_BEST} "
        f"(gain {ROLLING_BEST - start_best:+d} vs start {start_best})\n"
        f"> **Kept:** {kept_count}  |  **Tried:** {i}\n"
        f"> **S-Curve:**    acc={CURRENT_SCORES['S-Curve']['acc']} sm={CURRENT_SCORES['S-Curve']['smooth']}\n"
        f"> **Figure-ish:** acc={CURRENT_SCORES['Figure-ish']['acc']} sm={CURRENT_SCORES['Figure-ish']['smooth']}\n"
        f"> **Grand Prix:**  acc={CURRENT_SCORES['Grand Prix']['acc']} sm={CURRENT_SCORES['Grand Prix']['smooth']}\n"
    )
    with open(RESULTS_MD, "a", encoding="utf-8") as f:
        f.write(summary)
    print(f"\n{'='*70}")
    print(f"DONE. rollingBest={ROLLING_BEST}  gain={ROLLING_BEST-start_best:+d}  kept={kept_count}/{i}")


if __name__ == "__main__":
    sys.exit(main() or 0)
