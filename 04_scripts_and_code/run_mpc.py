"""
Automated experiment runner for the MPC controller on the Ottopia robot-path-tracker challenge.

Modeled exactly on rerun_fgp.py. Tests the new MPC (Model Predictive Control) steering
layer added to agent_controller_mpc.js.

Key new parameters (all in CFG_UNIVERSAL_BEST, patchable via CFG_TRACK_OVERRIDES):
  useMPC       — master enable (only activates in "path" mode, never detour/rejoin)
  mpcHorizon   — prediction steps (tune: 3–7)
  mpcDt        — time per step in seconds (keep fixed at 0.1)
  mpcCandidates — number of steering candidates sampled (tune: 5–13)
  mpcSteerRange — steerRaw sample range ±1.5 (keep fixed)
  mpcTurnRate  — MOST CRITICAL: angular rate = steerRaw × v × mpcTurnRate (tune: 0.25–0.80)
  W_CTE        — cross-track error cost weight (tune: 0.5–3.0)
  W_HEAD       — heading error cost weight (tune: 0.2–1.2)
  W_SMOOTH     — steering smoothness cost weight (tune: 0.1–1.5)
  W_DISCOUNT   — temporal discount factor (tune: 0.85–1.0)

Usage:
    cd homework/ottopia
    python run_mpc.py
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

BASE          = Path(__file__).parent
CONTROLLER    = BASE / "agent_controller_mpc.js"
RESULTS_MD    = BASE / "run_mpc_results.md"
RESULTS_JSON  = BASE / "run_mpc_results.json"
SIMULATOR_URL = "https://ottopia-tech.github.io/robot-path-tracker-challenge/"

TRACK_VALS  = {"S-Curve": "0", "Figure-ish": "1", "Grand Prix": "2"}
TRACK_LABEL = {0: "S-Curve", 1: "Figure-ish", 2: "Grand Prix"}

# ── Smoke mode flag ────────────────────────────────────────────────────────────
# When True: run only SMOKE_EXPERIMENTS (5 exps, fast calibration check).
# When False: run FULL_EXPERIMENTS (~48 exps, systematic parameter sweep).
SMOKE_ONLY  = False

# ── Resume control ─────────────────────────────────────────────────────────────
RESUME_FROM = "MPC-M2"  # Skip A-M1 (ALL completed + M1 catastrophic reject), start at M2

# ── Architecture own-best tracking ──────────────────────────────────────────────
# PD baseline for reference only: 7040  Target: 7150+
# KEEP condition: acc+smooth per track (both components matter for total score)
# State after all A-K experiments:
#   SC: E2 KEEP acc=853/sm=370 | Fish: E3 KEEP acc=798/sm=358 | GP: J1 KEEP acc=779/sm=360
ROLLING_BEST = 6729

CURRENT_SCORES = {
    "S-Curve":    {"acc": 853, "smooth": 370},  # E2 KEEP
    "Figure-ish": {"acc": 798, "smooth": 358},  # E3 KEEP
    "Grand Prix":  {"acc": 779, "smooth": 360},  # J1 KEEP (improved from 734/357)
}

# ── CFG_STATE — after J1 KEEP (W_DISCOUNT=1.00 added for GP only) ─────────────
# E2 KEEP SC: mpcHorizon=6, W_HEAD=1.20, W_SMOOTH=0.10
# E3 KEEP Fish: mpcHorizon=8, mpcTurnRate=0.45, W_HEAD=0.80
# J1 KEEP GP: W_DISCOUNT=1.00 (on top of F2: mpcTurnRate=0.55, W_CTE=2.00, W_HEAD=0.80)
CFG_STATE = {
    0: {  # S-Curve — E2 KEEP
        "fixedInputCalib": {"alphaOffset": -0.10, "vMaxCap": 5.0},
        "kV": 1.00,
        "maxSteerStep": 0.06,
        "kH": 1.60,
        "kPH": 0.15,
        "kTurnSlow": 0.55,
        "throttleAlpha": 0.75,
        "betaHeading": 0.25,
        "useMPC": True,
        "mpcTurnRate": 0.80,
        "W_CTE": 0.50,
        "W_HEAD": 1.20,
        "W_SMOOTH": 0.10,
        "mpcHorizon": 6,
    },
    1: {  # Figure-ish — E3 KEEP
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
        "useMPC": True,
        "mpcTurnRate": 0.45,
        "W_HEAD": 0.80,
        "mpcHorizon": 8,
    },
    2: {  # Grand Prix — J1 KEEP: W_DISCOUNT=1.00 added
        "kH": 1.45,
        "kPH": 0.05,
        "betaHeading": 0.25,
        "Ndetect": 2,
        "fixedInputCalib": {"steeringScale": 0.50, "alphaOffset": -0.10, "lookaheadScale": 0.95, "vMaxCap": 5.5},
        "useMPC": True,
        "mpcTurnRate": 0.55,
        "W_CTE": 2.00,
        "W_HEAD": 0.80,
        "mpcHorizon": 6,
        "W_DISCOUNT": 1.00,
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

def _apply_changes(cfg, per_track_changes):
    """Apply per-track specific changes.
    per_track_changes: dict {track_id (int): [(key, value), ...]}
    Each track gets its OWN tuned values — not the same value for all.
    """
    new = copy.deepcopy(cfg)
    for track_id, changes in per_track_changes.items():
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
    def _do_inject_and_click():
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

    # State-comparison approach: capture page DOM before clicking, compare after run.
    # Detects even instant-diverge runs (< 1 second) — fixes Phase 1 race condition.
    def _page_state():
        return page.evaluate("""() => {
            const vals = Array.from(document.querySelectorAll('.rr-val')).map(e => e.textContent.trim());
            const sum = (document.querySelector('.result-summary') || {}).textContent || '';
            return vals.join(',') + '|' + sum;
        }""")

    for attempt in range(3):
        pre_state = _page_state()
        _do_inject_and_click()
        # Wait for run to complete. Button shows '■ Stop' while running, '▶ Start Run' when done.
        # Use 'Stop' absence check — avoids unicode character encoding issues (▶ = U+25B6).
        for _ in range(100):  # 300s max per run
            time.sleep(3)
            if "Stop" not in page.evaluate("() => document.getElementById('startRunBtn').textContent"):
                break
        else:
            # Timeout: force-stop a stuck run (e.g. Fish infinite loop)
            if "Stop" in page.evaluate("() => document.getElementById('startRunBtn').textContent"):
                page.evaluate("() => document.getElementById('startRunBtn').click()")
                time.sleep(2)
        time.sleep(0.5)
        # Accept if page state changed — confirms run executed (even instant-diverge)
        if _page_state() != pre_state:
            break
        # State unchanged — click ignored (broken page state). Recover via full reload.
        print(f"\n  ⚠️ click ignored (attempt {attempt+1}/3), recovering...", end=" ", flush=True)
        page.goto(SIMULATOR_URL)
        page.wait_for_load_state("networkidle")
        time.sleep(2)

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

# ── Smoke experiments — 5 experiments ─────────────────────────────────────────
# Focus: is mpcTurnRate=0.50 the right calibration? Bracket on Figure-ish (most
# complex track = best diagnostic signal). Also spot-check GP and S-Curve.

SMOKE_EXPERIMENTS = [
    # One experiment, all 3 tracks, per-track smart initial mpcTurnRate.
    # SC=0.75 (tight turns, smoke confirmed), Fish=0.35 (prior best), GP=0.40 (wide turns estimate).
    {"id":"MPC-S1","desc":"Initial activation per-track: SC=0.75, Fish=0.35, GP=0.40",
     "changes":{
         0: [("useMPC",True),("mpcTurnRate",0.75)],   # S-Curve
         1: [("useMPC",True),("mpcTurnRate",0.35)],   # Figure-ish
         2: [("useMPC",True),("mpcTurnRate",0.40)],   # Grand Prix
     }},
]

# ── Full experiments — 21 experiments ─────────────────────────────────────────
# Architecture: each experiment applies DIFFERENT per-track values simultaneously,
# runs all 3 tracks, then KEEPs independently per track.
# SC range: [0.50–1.00] (tight turns, smoke=0.75)
# Fish range: [0.15–0.45] (bowtie, prior best=0.35, progress forgiven)
# GP range: [0.25–0.65] (wide turns, estimate=0.40)
# One experiment = 3 tuning decisions. No wasted runs.

FULL_EXPERIMENTS = [

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP A: mpcTurnRate sweep — 7 experiments cover full range for ALL tracks
    # Each row tests a different bracket of the search space per track.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-A1","desc":"mpcTurnRate bracket 1 — SC=0.50, Fish=0.15, GP=0.25 (low end all tracks)",
     "changes":{0:[("useMPC",True),("mpcTurnRate",0.50)],
                1:[("useMPC",True),("mpcTurnRate",0.15)],
                2:[("useMPC",True),("mpcTurnRate",0.25)]}},
    {"id":"MPC-A2","desc":"mpcTurnRate bracket 2 — SC=0.60, Fish=0.20, GP=0.30",
     "changes":{0:[("useMPC",True),("mpcTurnRate",0.60)],
                1:[("useMPC",True),("mpcTurnRate",0.20)],
                2:[("useMPC",True),("mpcTurnRate",0.30)]}},
    {"id":"MPC-A3","desc":"mpcTurnRate bracket 3 — SC=0.70, Fish=0.25, GP=0.35",
     "changes":{0:[("useMPC",True),("mpcTurnRate",0.70)],
                1:[("useMPC",True),("mpcTurnRate",0.25)],
                2:[("useMPC",True),("mpcTurnRate",0.35)]}},
    {"id":"MPC-A4","desc":"mpcTurnRate bracket 4 — SC=0.75, Fish=0.30, GP=0.40 (near estimated best per track)",
     "changes":{0:[("useMPC",True),("mpcTurnRate",0.75)],
                1:[("useMPC",True),("mpcTurnRate",0.30)],
                2:[("useMPC",True),("mpcTurnRate",0.40)]}},
    {"id":"MPC-A5","desc":"mpcTurnRate bracket 5 — SC=0.80, Fish=0.35, GP=0.45",
     "changes":{0:[("useMPC",True),("mpcTurnRate",0.80)],
                1:[("useMPC",True),("mpcTurnRate",0.35)],
                2:[("useMPC",True),("mpcTurnRate",0.45)]}},
    {"id":"MPC-A6","desc":"mpcTurnRate bracket 6 — SC=0.90, Fish=0.40, GP=0.55",
     "changes":{0:[("useMPC",True),("mpcTurnRate",0.90)],
                1:[("useMPC",True),("mpcTurnRate",0.40)],
                2:[("useMPC",True),("mpcTurnRate",0.55)]}},
    {"id":"MPC-A7","desc":"mpcTurnRate bracket 7 — SC=1.00, Fish=0.45, GP=0.65 (upper end all tracks)",
     "changes":{0:[("useMPC",True),("mpcTurnRate",1.00)],
                1:[("useMPC",True),("mpcTurnRate",0.45)],
                2:[("useMPC",True),("mpcTurnRate",0.65)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP B: W_CTE sweep — 3 experiments, each track keeps its best mpcTurnRate
    # Fish gets stronger CTE values (needs more path-following force at bowtie).
    # Placeholder mpcTurnRate values — runner uses CFG_STATE (kept from Group A).
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-B1","desc":"W_CTE low — SC=0.50, Fish=1.50, GP=0.50 (less path force, SC/GP looser)",
     "changes":{0:[("useMPC",True),("W_CTE",0.50)],
                1:[("useMPC",True),("W_CTE",1.50)],
                2:[("useMPC",True),("W_CTE",0.50)]}},
    {"id":"MPC-B2","desc":"W_CTE mid — SC=1.50, Fish=2.50, GP=1.50 (stronger correction)",
     "changes":{0:[("useMPC",True),("W_CTE",1.50)],
                1:[("useMPC",True),("W_CTE",2.50)],
                2:[("useMPC",True),("W_CTE",1.50)]}},
    {"id":"MPC-B3","desc":"W_CTE high — SC=2.50, Fish=3.50, GP=2.50 (dominant path-following)",
     "changes":{0:[("useMPC",True),("W_CTE",2.50)],
                1:[("useMPC",True),("W_CTE",3.50)],
                2:[("useMPC",True),("W_CTE",2.50)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP C: W_HEAD sweep — 3 experiments, per-track heading weight
    # Fish gets stronger heading to align through bowtie crossing.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-C1","desc":"W_HEAD low — SC=0.20, Fish=0.40, GP=0.20 (loose heading alignment)",
     "changes":{0:[("useMPC",True),("W_HEAD",0.20)],
                1:[("useMPC",True),("W_HEAD",0.40)],
                2:[("useMPC",True),("W_HEAD",0.20)]}},
    {"id":"MPC-C2","desc":"W_HEAD mid — SC=0.60, Fish=0.80, GP=0.60 (balanced heading)",
     "changes":{0:[("useMPC",True),("W_HEAD",0.60)],
                1:[("useMPC",True),("W_HEAD",0.80)],
                2:[("useMPC",True),("W_HEAD",0.60)]}},
    {"id":"MPC-C3","desc":"W_HEAD high — SC=1.20, Fish=1.40, GP=1.20 (dominant heading alignment)",
     "changes":{0:[("useMPC",True),("W_HEAD",1.20)],
                1:[("useMPC",True),("W_HEAD",1.40)],
                2:[("useMPC",True),("W_HEAD",1.20)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP D: W_SMOOTH sweep — 2 experiments, aggressiveness vs smoothness score
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-D1","desc":"W_SMOOTH low — all tracks=0.10 (aggressive, prioritise path over smoothness)",
     "changes":{0:[("useMPC",True),("W_SMOOTH",0.10)],
                1:[("useMPC",True),("W_SMOOTH",0.10)],
                2:[("useMPC",True),("W_SMOOTH",0.10)]}},
    {"id":"MPC-D2","desc":"W_SMOOTH high — all tracks=1.50 (smooth steering, better smooth score)",
     "changes":{0:[("useMPC",True),("W_SMOOTH",1.50)],
                1:[("useMPC",True),("W_SMOOTH",1.50)],
                2:[("useMPC",True),("W_SMOOTH",1.50)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP E: mpcHorizon sweep — 3 experiments
    # Fish needs longer horizon to plan through bowtie crossover.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-E1","desc":"mpcHorizon medium — SC=5, Fish=6, GP=5 (Fish gets extra foresight)",
     "changes":{0:[("useMPC",True),("mpcHorizon",5)],
                1:[("useMPC",True),("mpcHorizon",6)],
                2:[("useMPC",True),("mpcHorizon",5)]}},
    {"id":"MPC-E2","desc":"mpcHorizon extended — SC=6, Fish=7, GP=6",
     "changes":{0:[("useMPC",True),("mpcHorizon",6)],
                1:[("useMPC",True),("mpcHorizon",7)],
                2:[("useMPC",True),("mpcHorizon",6)]}},
    {"id":"MPC-E3","desc":"mpcHorizon max — SC=7, Fish=8, GP=7 (maximum foresight for all tracks)",
     "changes":{0:[("useMPC",True),("mpcHorizon",7)],
                1:[("useMPC",True),("mpcHorizon",8)],
                2:[("useMPC",True),("mpcHorizon",7)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP F: All-best combos — combine best params from A–E per track
    # Runner uses CFG_STATE (all kept params from previous groups).
    # These experiments layer the best mpcTurnRate + W_CTE + W_HEAD together.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-F1","desc":"Combo best mpcTurnRate + W_CTE=2.0/3.0/2.0 + W_HEAD=0.80/1.00/0.80",
     "changes":{0:[("useMPC",True),("W_CTE",2.00),("W_HEAD",0.80)],
                1:[("useMPC",True),("W_CTE",3.00),("W_HEAD",1.00)],
                2:[("useMPC",True),("W_CTE",2.00),("W_HEAD",0.80)]}},
    {"id":"MPC-F2","desc":"Combo best all params + mpcHorizon=6/7/6 (everything stacked)",
     "changes":{0:[("useMPC",True),("W_CTE",2.00),("W_HEAD",0.80),("mpcHorizon",6)],
                1:[("useMPC",True),("W_CTE",3.00),("W_HEAD",1.00),("mpcHorizon",7)],
                2:[("useMPC",True),("W_CTE",2.00),("W_HEAD",0.80),("mpcHorizon",6)]}},
    {"id":"MPC-F3","desc":"Combo best all params + W_SMOOTH=0.10 (aggressive final push)",
     "changes":{0:[("useMPC",True),("W_CTE",2.00),("W_HEAD",0.80),("W_SMOOTH",0.10),("mpcHorizon",6)],
                1:[("useMPC",True),("W_CTE",3.00),("W_HEAD",1.00),("W_SMOOTH",0.10),("mpcHorizon",7)],
                2:[("useMPC",True),("W_CTE",2.00),("W_HEAD",0.80),("W_SMOOTH",0.10),("mpcHorizon",6)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP G: W_SMOOTH sweep — target smooth score headroom (69 pts available)
    # KEEP condition now: acc+smooth — so W_SMOOTH that trades tiny acc loss for
    # big smooth gain will now be KEPT. W_SMOOTH higher = smoother steering output.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-G1","desc":"W_SMOOTH high — SC=0.80 Fish=1.00 GP=0.80 (smooth score focus)",
     "changes":{0:[("useMPC",True),("W_SMOOTH",0.80)],
                1:[("useMPC",True),("W_SMOOTH",1.00)],
                2:[("useMPC",True),("W_SMOOTH",0.80)]}},
    {"id":"MPC-G2","desc":"W_SMOOTH very high — SC=1.20 Fish=1.50 GP=1.20",
     "changes":{0:[("useMPC",True),("W_SMOOTH",1.20)],
                1:[("useMPC",True),("W_SMOOTH",1.50)],
                2:[("useMPC",True),("W_SMOOTH",1.20)]}},
    {"id":"MPC-G3","desc":"W_SMOOTH moderate — SC=0.40 Fish=0.60 GP=0.40 (light smooth, balance point)",
     "changes":{0:[("useMPC",True),("W_SMOOTH",0.40)],
                1:[("useMPC",True),("W_SMOOTH",0.60)],
                2:[("useMPC",True),("W_SMOOTH",0.40)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP H: mpcHorizon shorter for Fish (fix bowtie confusion)
    # Fish with horizon=8 may over-plan into the bowtie crossing loop.
    # Shorter horizon = reactive, less confused = better acc at crossing.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-H1","desc":"Fish horizon short — SC=6 Fish=5 GP=6 (Fish less lookahead at bowtie)",
     "changes":{0:[("useMPC",True),("mpcHorizon",6)],
                1:[("useMPC",True),("mpcHorizon",5)],
                2:[("useMPC",True),("mpcHorizon",6)]}},
    {"id":"MPC-H2","desc":"Fish horizon shorter — SC=5 Fish=4 GP=5",
     "changes":{0:[("useMPC",True),("mpcHorizon",5)],
                1:[("useMPC",True),("mpcHorizon",4)],
                2:[("useMPC",True),("mpcHorizon",5)]}},
    {"id":"MPC-H3","desc":"Fish horizon minimal — SC=4 Fish=3 GP=4 (minimal lookahead)",
     "changes":{0:[("useMPC",True),("mpcHorizon",4)],
                1:[("useMPC",True),("mpcHorizon",3)],
                2:[("useMPC",True),("mpcHorizon",4)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP I: mpcCandidates increase (finer steering decisions)
    # More candidates = finer granularity = better path choices at each step.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-I1","desc":"mpcCandidates=11 all tracks (finer steering granularity)",
     "changes":{0:[("useMPC",True),("mpcCandidates",11)],
                1:[("useMPC",True),("mpcCandidates",11)],
                2:[("useMPC",True),("mpcCandidates",11)]}},
    {"id":"MPC-I2","desc":"mpcCandidates=13 Fish only — most complex track gets more options",
     "changes":{0:[("useMPC",True),("mpcCandidates",11)],
                1:[("useMPC",True),("mpcCandidates",13)],
                2:[("useMPC",True),("mpcCandidates",11)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP J: W_DISCOUNT exploration (temporal weighting of cost steps)
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-J1","desc":"W_DISCOUNT=1.00 all tracks (no decay, equal weight all horizon steps)",
     "changes":{0:[("useMPC",True),("W_DISCOUNT",1.00)],
                1:[("useMPC",True),("W_DISCOUNT",1.00)],
                2:[("useMPC",True),("W_DISCOUNT",1.00)]}},
    {"id":"MPC-J2","desc":"W_DISCOUNT tight — SC=0.95 Fish=0.85 GP=0.95 (Fish near-future focused)",
     "changes":{0:[("useMPC",True),("W_DISCOUNT",0.95)],
                1:[("useMPC",True),("W_DISCOUNT",0.85)],
                2:[("useMPC",True),("W_DISCOUNT",0.95)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP K: Grand combos — best G+H+I stacked per track
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-K1","desc":"Smooth combo — SC: W_SMOOTH=0.80/cand=11 | Fish: W_SMOOTH=1.0/horizon=5/cand=11 | GP: W_SMOOTH=0.80/cand=11",
     "changes":{
         0:[("useMPC",True),("W_SMOOTH",0.80),("mpcCandidates",11)],
         1:[("useMPC",True),("W_SMOOTH",1.00),("mpcHorizon",5),("mpcCandidates",11)],
         2:[("useMPC",True),("W_SMOOTH",0.80),("mpcCandidates",11)]}},
    {"id":"MPC-K2","desc":"Full combo — W_SMOOTH + best horizon + cand=11 + W_DISCOUNT=0.95 all tracks",
     "changes":{
         0:[("useMPC",True),("W_SMOOTH",0.80),("mpcCandidates",11),("W_DISCOUNT",0.95),("mpcHorizon",6)],
         1:[("useMPC",True),("W_SMOOTH",1.00),("mpcHorizon",5),("mpcCandidates",11),("W_DISCOUNT",0.90)],
         2:[("useMPC",True),("W_SMOOTH",0.80),("mpcCandidates",11),("W_DISCOUNT",0.95),("mpcHorizon",6)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP L: W_SMOOTH targeted sweep — fixed horizons (SC=6, Fish=8, GP=6)
    # With W_DISCOUNT=1.00 locked in for GP. Focus on finding the acc+smooth sweet spot.
    # Previous W_SMOOTH exps (G1-G3) ran with correct KEEP condition — these go finer.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-L1","desc":"W_SMOOTH=0.20 all tracks (just above previous 0.10 baseline)",
     "changes":{0:[("useMPC",True),("W_SMOOTH",0.20)],
                1:[("useMPC",True),("W_SMOOTH",0.20)],
                2:[("useMPC",True),("W_SMOOTH",0.20)]}},
    {"id":"MPC-L2","desc":"W_SMOOTH=0.30 all tracks",
     "changes":{0:[("useMPC",True),("W_SMOOTH",0.30)],
                1:[("useMPC",True),("W_SMOOTH",0.30)],
                2:[("useMPC",True),("W_SMOOTH",0.30)]}},
    {"id":"MPC-L3","desc":"W_SMOOTH asymmetric — SC=0.20 Fish=0.40 GP=0.20 (Fish gets more smoothing)",
     "changes":{0:[("useMPC",True),("W_SMOOTH",0.20)],
                1:[("useMPC",True),("W_SMOOTH",0.40)],
                2:[("useMPC",True),("W_SMOOTH",0.20)]}},
    {"id":"MPC-L4","desc":"W_SMOOTH asymmetric heavy — SC=0.50 Fish=0.80 GP=0.50",
     "changes":{0:[("useMPC",True),("W_SMOOTH",0.50)],
                1:[("useMPC",True),("W_SMOOTH",0.80)],
                2:[("useMPC",True),("W_SMOOTH",0.50)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP M: W_CTE fine-tune per track (path-following stiffness)
    # SC: current 0.50, GP: current 2.00, Fish: no W_CTE set
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-M1","desc":"W_CTE SC higher — SC=1.00 Fish=1.00 GP=2.00 (SC more path-stiff, Fish adds CTE)",
     "changes":{0:[("useMPC",True),("W_CTE",1.00)],
                1:[("useMPC",True),("W_CTE",1.00)],
                2:[("useMPC",True),("W_CTE",2.00)]}},
    {"id":"MPC-M2","desc":"W_CTE balanced — SC=1.50 Fish=1.50 GP=2.50",
     "changes":{0:[("useMPC",True),("W_CTE",1.50)],
                1:[("useMPC",True),("W_CTE",1.50)],
                2:[("useMPC",True),("W_CTE",2.50)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP N: mpcTurnRate fine-tune around current bests
    # SC: 0.80, Fish: 0.45, GP: 0.55 — bracket tightly
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-N1","desc":"mpcTurnRate fine — SC=0.75 Fish=0.40 GP=0.50 (slightly lower all)",
     "changes":{0:[("useMPC",True),("mpcTurnRate",0.75)],
                1:[("useMPC",True),("mpcTurnRate",0.40)],
                2:[("useMPC",True),("mpcTurnRate",0.50)]}},
    {"id":"MPC-N2","desc":"mpcTurnRate fine — SC=0.85 Fish=0.50 GP=0.60 (slightly higher all)",
     "changes":{0:[("useMPC",True),("mpcTurnRate",0.85)],
                1:[("useMPC",True),("mpcTurnRate",0.50)],
                2:[("useMPC",True),("mpcTurnRate",0.60)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP O: Grand combos — best L+M+N stacked per track
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"MPC-O1","desc":"Full MPC combo — W_SMOOTH=0.30/W_CTE tune/mpcTurnRate best per track",
     "changes":{
         0:[("useMPC",True),("W_SMOOTH",0.30),("W_CTE",1.00),("mpcTurnRate",0.80)],
         1:[("useMPC",True),("W_SMOOTH",0.40),("W_CTE",1.00),("mpcTurnRate",0.45)],
         2:[("useMPC",True),("W_SMOOTH",0.30),("W_CTE",2.00),("mpcTurnRate",0.55)]}},
    {"id":"MPC-O2","desc":"Full MPC combo heavy — all weights pushed, W_DISCOUNT=1.00 locked",
     "changes":{
         0:[("useMPC",True),("W_SMOOTH",0.50),("W_CTE",1.50),("mpcTurnRate",0.80),("W_DISCOUNT",1.00)],
         1:[("useMPC",True),("W_SMOOTH",0.80),("W_CTE",1.50),("mpcTurnRate",0.45),("W_DISCOUNT",1.00)],
         2:[("useMPC",True),("W_SMOOTH",0.50),("W_CTE",2.50),("mpcTurnRate",0.55),("W_DISCOUNT",1.00)]}},

]

# ── Main loop ──────────────────────────────────────────────────────────────────

def main():
    global ROLLING_BEST, CURRENT_SCORES, CFG_STATE

    experiments = SMOKE_EXPERIMENTS if SMOKE_ONLY else FULL_EXPERIMENTS
    total = len(experiments)
    start_best = ROLLING_BEST

    if SMOKE_ONLY:
        print("⚠️  SMOKE_ONLY=True — running 5 smoke experiments. Set SMOKE_ONLY=False for full batch.")
    print(f"\nOttopia MPC Experiment Runner — {total} experiments")
    print(f"Baseline: rollingBest={ROLLING_BEST}")
    print(f"  S-Curve:    acc={CURRENT_SCORES['S-Curve']['acc']} sm={CURRENT_SCORES['S-Curve']['smooth']}")
    print(f"  Figure-ish: acc={CURRENT_SCORES['Figure-ish']['acc']} sm={CURRENT_SCORES['Figure-ish']['smooth']}")
    print(f"  Grand Prix: acc={CURRENT_SCORES['Grand Prix']['acc']} sm={CURRENT_SCORES['Grand Prix']['smooth']}")
    print(f"No early-stop — running ALL {total} experiments\n")

    if not RESULTS_MD.exists():
        with open(RESULTS_MD, "w", encoding="utf-8") as f:
            f.write("# MPC Experiment Results\n")
            f.write(f"> Started: {datetime.now().isoformat()}\n")
            f.write(f"> rollingBest at start: {ROLLING_BEST}\n")
            f.write(f"> SMOKE_ONLY: {SMOKE_ONLY}  |  Experiments: {total}\n\n")
            f.write("| # | Change | S-acc | S-sm | F-acc | F-sm | GP-acc | GP-sm | Total | Δ | Decision | Insight |\n")
            f.write("|---|--------|-------|------|-------|------|--------|-------|-------|---|----------|--------|\n")

    base_code = CONTROLLER.read_text(encoding="utf-8")
    consec_rejects = 0
    kept_count = 0
    kept_experiments = []  # track which experiments were KEEPs

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=False)
        page = browser.new_page()
        page.set_viewport_size({"width": 1600, "height": 900})
        page.goto(SIMULATOR_URL)
        page.wait_for_load_state("networkidle")
        time.sleep(2)

        resuming = bool(RESUME_FROM)

        for i, exp in enumerate(experiments, 1):
            exp_id      = exp["id"]
            desc        = exp["desc"]
            per_track   = exp["changes"]  # {track_id: [(key, val), ...]}

            # Resume support — skip experiments before RESUME_FROM
            if resuming:
                if exp_id == RESUME_FROM:
                    resuming = False
                else:
                    print(f"[{i}/{total}] SKIP (already run) — {exp_id}")
                    continue

            track_labels = "+".join(TRACK_LABEL[t] for t in sorted(per_track))
            print(f"\n{'='*70}")
            print(f"[{i}/{total}] {exp_id} — {track_labels}")
            print(f"  {desc}")
            print(f"  rollingBest={ROLLING_BEST}  consec_rejects={consec_rejects}  kept={kept_count}")

            try:
                new_cfg  = _apply_changes(CFG_STATE, per_track)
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

            # ── Per-track independent KEEP/REJECT ──────────────────────────
            # Each track in this experiment gets its own verdict.
            # Tracks NOT in per_track run with unchanged config — captured but not judged.
            kept_tracks    = []
            rejected_notes = []

            for tid, tchanges in per_track.items():
                tname     = TRACK_LABEL[tid]
                t_res     = results[tname]
                t_old_acc = CURRENT_SCORES[tname]["acc"]
                t_new_acc = t_res["acc"]

                if t_res["collision"] or t_res["diverged"]:
                    rejected_notes.append(f"{tname}:COLLISION")
                    print(f"    ❌ {tname}: collision/diverged — reject this track only")
                    continue

                # KEEP condition: acc+smooth combined (both components matter for total score)
                if t_new_acc + t_res["smooth"] > t_old_acc + CURRENT_SCORES[tname]["smooth"]:
                    CFG_STATE[tid] = new_cfg[tid]
                    CURRENT_SCORES[tname] = {"acc": t_new_acc, "smooth": t_res["smooth"]}
                    kept_tracks.append(tname)
                    delta_a = t_new_acc - t_old_acc
                    print(f"    ✅ {tname}: acc {t_old_acc}→{t_new_acc} ({delta_a:+d}) sm→{t_res['smooth']}")
                else:
                    rejected_notes.append(tname)
                    print(f"    ❌ {tname}: acc {t_old_acc}→{t_new_acc} (no improvement)")

            # Tracks not in experiment — capture if acc+smooth improved
            for tid2, tname2 in TRACK_LABEL.items():
                if tid2 in per_track:
                    continue
                r2 = results[tname2]
                old2 = CURRENT_SCORES[tname2]
                if r2["acc"] + r2["smooth"] > old2["acc"] + old2["smooth"]:
                    CURRENT_SCORES[tname2] = {
                        "acc":    r2["acc"],
                        "smooth": r2["smooth"],
                    }

            if kept_tracks:
                decision = f"✅ KEEP [{', '.join(kept_tracks)}]"
                ROLLING_BEST = total_score
                kept_count += 1
                consec_rejects = 0
                # Re-patch with updated CFG_STATE (kept tracks changed, others unchanged)
                new_code = _patch_controller(base_code, CFG_STATE)
                CONTROLLER.write_text(new_code, encoding="utf-8")
                base_code = CONTROLLER.read_text(encoding="utf-8")
                kept_experiments.append({
                    "id": exp_id,
                    "kept_tracks": kept_tracks,
                    "changes": {t: tch for t, tch in per_track.items()},
                })
                _git_commit(f"[MPC] {exp_id}: {desc[:50]} | kept={kept_tracks} | total={ROLLING_BEST}")
            else:
                decision = f"❌ REJECT ALL ({', '.join(rejected_notes)})"
                CONTROLLER.write_text(_patch_controller(base_code, CFG_STATE), encoding="utf-8")
                consec_rejects += 1

            insight = _make_insight(results, delta, decision)
            _log(exp_id, desc, results, total_score, delta, decision, insight)
            print(f"  → {decision}  total={total_score}  Δ{delta:+d}  rollingBest={ROLLING_BEST}")
            print(f"     SC acc={results['S-Curve']['acc']}  Fish acc={results['Figure-ish']['acc']}  GP acc={results['Grand Prix']['acc']}")

        browser.close()

    # ── Post-run summary ───────────────────────────────────────────────────────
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

    # ── Smoke guidance ─────────────────────────────────────────────────────────
    if SMOKE_ONLY:
        if kept_count > 0:
            # Find the best mpcTurnRate from KEEPs (new format: changes is dict {tid: [(key,val)]})
            best_rate = None
            for k in kept_experiments:
                for tid, tchanges in k["changes"].items():
                    for param, val in tchanges:
                        if param == "mpcTurnRate":
                            best_rate = val
                            break
            rate_str = f"{best_rate:.2f}" if best_rate is not None else "???"
            print(
                f"\n✅ Smoke passed — MPC architecture shows improvement. "
                f"Best mpcTurnRate seen: {rate_str}. "
                f"Per-track best is in CFG_STATE. Set SMOKE_ONLY=False to run full experiments."
            )
        else:
            print(
                "\n⚠️  No smoke improvements — mpcTurnRate calibration may be off. "
                "Check MPC-S1/S2/S3 scores and adjust range before full run."
            )


if __name__ == "__main__":
    main()
