"""
Automated experiment runner for the PID+FF controller (agent_controller_pidff.js).

New params under test — all live in CFG_UNIVERSAL_BEST, patchable via CFG_TRACK_OVERRIDES:
  kIH             — integral heading gain (anti-windup clamp at kIHMax=0.15). Range: 0.03–0.12
  kFF             — feedforward gain from path curvature. Range: 0.10–0.40
  ffLookaheadDist — curvature estimation horizon in meters. Range: 5–12

Steer formula:
  steerRaw = kH*eHeading + kPH*ePathHeading + kCT*eCT + kIH*integral + kFF*curvature

Baseline: 7040 (same as rerun_fgp.py — Overnight 2.0 verified 2026-04-08).

Usage:
    cd homework/ottopia
    python run_pidff.py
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
CONTROLLER    = BASE / "agent_controller_pidff.js"
RESULTS_MD    = BASE / "run_pidff_results.md"
RESULTS_JSON  = BASE / "run_pidff_results.json"
SIMULATOR_URL = "https://ottopia-tech.github.io/robot-path-tracker-challenge/"

TRACK_VALS  = {"S-Curve": "0", "Figure-ish": "1", "Grand Prix": "2"}
TRACK_LABEL = {0: "S-Curve", 1: "Figure-ish", 2: "Grand Prix"}

# ── Run mode ────────────────────────────────────────────────────────────────────
# True  → run only SMOKE_EXPERIMENTS (5 experiments; verify kIH/kFF helps at all)
# False → run FULL_EXPERIMENTS (~45 experiments across groups A-L)
SMOKE_ONLY = False

# ── Resume control ───────────────────────────────────────────────────────────────
RESUME_FROM = "PIDFF-BL1"  # Final batch: Fish new baseline + fresh SC/GP ideas

# ── Architecture own-best tracking ──────────────────────────────────────────────
# PD baseline: 7040  Current best: 7057  Target: 7100+
# KEEP condition: acc+smooth per track
# Round 4 KEEPs:
#   T1 KEEP [SC]: kH=1.50 → SC sm 372→373
#   V3 KEEP [Fish]: la=1.05 → Fish acc 868→870
#   W1 KEEP [SC]: kH=1.60+betaH=0.30 → SC acc 885→888, sm 373→371
# Round 5 KEEPs:
#   X3 KEEP [SC]: maxSteerStep=0.05 → SC smooth 371→373, acc 888→887 (net +1)
#   Fish betaHeading=0.35 persisted in JS (CFG_STATE sync fix)
#   AA4 KEEP [GP]: betaHeading=0.30+kV=1.00 → GP acc 869→870 (net +1)
# Overnight 200-exp run KEEPs:
#   AD1 KEEP [SC]: kIH=0.02 → SC acc 887→888
#   AH1 KEEP [GP]: kTurnSlow=0.45 → GP acc 870→871
#   AO1 KEEP [SC]: kPH=0.10 → SC smooth 373→374
# Follow-up 35-exp run KEEPs:
#   BI3 KEEP [Fish]: kH=1.30+betaHeading=0.30 → Fish acc 870→871
#   BI5 KEEP [Fish]: kH=1.30+kPH=0.05 → Fish smooth 377→378
ROLLING_BEST = 7059

CURRENT_SCORES = {
    "S-Curve":    {"acc": 888, "smooth": 374},  # AD1+AO1 KEEPs: kIH=0.02, kPH=0.10
    "Figure-ish": {"acc": 871, "smooth": 378},  # BI3+BI5 KEEPs: kH=1.30+betaH=0.30+kPH=0.05
    "Grand Prix":  {"acc": 871, "smooth": 377},  # AH1 KEEP: kTurnSlow=0.45
}

# ── CFG_STATE — accurate post-round-4 state ──────────────────────────────────────
# SC: W1 KEEP adds kH=1.60, betaHeading=0.30
# Fish: V3 KEEP adds fixedInputCalib.lookaheadScale=1.05
CFG_STATE = {
    0: {  # S-Curve — AD1+AO1 KEEPs: kIH=0.02, kPH=0.10
        "fixedInputCalib": {"alphaOffset": -0.10, "vMaxCap": 5.0, "lookaheadScale": 0.80},
        "kV": 1.00,
        "maxSteerStep": 0.05,
        "kH": 1.60,
        "kPH": 0.10,           # AO1 KEEP (was 0.15)
        "kIH": 0.02,           # AD1 KEEP (was 0.0)
        "kTurnSlow": 0.55,
        "throttleAlpha": 0.75,
        "betaHeading": 0.30,
    },
    1: {  # Figure-ish — BI3+BI5 KEEPs: kH=1.30, betaHeading=0.30, kPH=0.05
        "fixedInputCalib": {"vMaxCap": 6.0, "steeringScale": 0.60, "lookaheadScale": 1.05},
        "vSoft": 0.65,
        "endApproachDist": 4.0,
        "endStopDist": 1.5,
        "endArmTicks": 2,
        "betaSpeed": 0.10,
        "betaHeading": 0.30,   # BI3 KEEP (was 0.35)
        "kH": 1.30,            # BI3 KEEP (was 1.25)
        "kPH": 0.05,           # BI5 KEEP (was 0.06)
        "steeringScale": 0.57,
        "kTurnSlow": 0.60,
        "Ndetect": 2,
        "bypassMinScale": 0.65,
        "detourPathBlend": 0.15,
        "kCT": 0.50,
        "throttleAlpha": 0.70,
    },
    2: {  # Grand Prix — AA4 + AH1 KEEPs: betaH=0.30, kV=1.00, kTurnSlow=0.45
        "kH": 1.45,
        "kPH": 0.05,
        "betaHeading": 0.30,
        "kV": 1.00,
        "kTurnSlow": 0.45,     # AH1 KEEP (was 0.50 default)
        "Ndetect": 2,
        "fixedInputCalib": {"steeringScale": 0.50, "alphaOffset": -0.10, "lookaheadScale": 0.95, "vMaxCap": 5.5},
    },
}

# ── JS serialization ─────────────────────────────────────────────────────────────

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

# ── Simulator helpers ─────────────────────────────────────────────────────────────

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

    # Two-phase click: confirm run STARTED (button leaves ►), then wait for completion.
    # If run never starts (post-collision broken JS state), reload page and retry.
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
        for _ in range(70):  # 210s max per run (3.5 min — good runs finish in <3 min)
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

# ── Smoke experiments (5) — does kIH/kFF help at all? ────────────────────────────

SMOKE_EXPERIMENTS = [
    # One experiment — all 3 tracks — kIH=0.03 (Fish known best; test SC/GP simultaneously)
    {"id":"PIDFF-S1","desc":"kIH=0.03 all tracks — Fish known best; discover if SC/GP also benefit",
     "changes":{
         0: [("kIH",0.03)],   # S-Curve
         1: [("kIH",0.03)],   # Figure-ish
         2: [("kIH",0.03)],   # Grand Prix
     }},
]

# ── Full experiments — 17 experiments ─────────────────────────────────────────
# Architecture: each experiment applies DIFFERENT per-track values simultaneously,
# runs all 3 tracks, then KEEPs independently per track (acc+smooth combined).
# KEEP condition: t_new_acc + t_new_smooth > t_old_acc + t_old_smooth
# Groups E-J focus on SMOOTH improvement — the remaining 69 pts of headroom.
# Starting from A1 state: SC acc=876/sm=369, Fish acc=867/sm=377, GP acc=868/sm=375

FULL_EXPERIMENTS = [

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP E: maxSteerStep reduction (smoother steering → smooth score ↑)
    # Current: 0.06 all tracks. Reduces jerk at heading corrections.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-E1","desc":"maxSteerStep reduce — SC=0.05 Fish=0.05 GP=0.05 (one step smoother all tracks)",
     "changes":{0:[("maxSteerStep",0.05)], 1:[("maxSteerStep",0.05)], 2:[("maxSteerStep",0.05)]}},
    {"id":"PIDFF-E2","desc":"maxSteerStep reduce — SC=0.04 Fish=0.04 GP=0.04 (two steps smoother)",
     "changes":{0:[("maxSteerStep",0.04)], 1:[("maxSteerStep",0.04)], 2:[("maxSteerStep",0.04)]}},
    {"id":"PIDFF-E3","desc":"maxSteerStep asymmetric — SC=0.05 Fish=0.04 GP=0.05 (Fish tightest curves gets most smoothing)",
     "changes":{0:[("maxSteerStep",0.05)], 1:[("maxSteerStep",0.04)], 2:[("maxSteerStep",0.05)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP F: throttleAlpha increase (smoother throttle profile → smooth score ↑)
    # Current: 0.75 SC, 0.75 Fish, 0.70 GP (estimated from A1 state).
    # Higher alpha = more filtering = less speed jerk.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-F1","desc":"throttleAlpha up — SC=0.80 Fish=0.70 GP=0.70",
     "changes":{0:[("throttleAlpha",0.80)], 1:[("throttleAlpha",0.70)], 2:[("throttleAlpha",0.70)]}},
    {"id":"PIDFF-F2","desc":"throttleAlpha up — SC=0.85 Fish=0.75 GP=0.75",
     "changes":{0:[("throttleAlpha",0.85)], 1:[("throttleAlpha",0.75)], 2:[("throttleAlpha",0.75)]}},
    {"id":"PIDFF-F3","desc":"throttleAlpha up — SC=0.90 Fish=0.80 GP=0.80 (strong smoothing)",
     "changes":{0:[("throttleAlpha",0.90)], 1:[("throttleAlpha",0.80)], 2:[("throttleAlpha",0.80)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP G: kFF re-test (curvature feedforward = pre-steering → smooth score ↑)
    # Previously rejected because KEEP only checked acc. Now acc+smooth is checked.
    # kFF pre-steers before curves → less reactive correction → smoother heading.
    # Fish kFF=0.10 (very small — Fish has bowtie crossing, too much kFF causes diverge).
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-G1","desc":"kFF low — SC=0.15 Fish=0.10 GP=0.15 (light pre-steering before curves)",
     "changes":{0:[("kFF",0.15)], 1:[("kFF",0.10)], 2:[("kFF",0.15)]}},
    {"id":"PIDFF-G2","desc":"kFF medium — SC=0.25 Fish=0.15 GP=0.25",
     "changes":{0:[("kFF",0.25)], 1:[("kFF",0.15)], 2:[("kFF",0.25)]}},
    {"id":"PIDFF-G3","desc":"kFF high — SC=0.35 Fish=0.20 GP=0.30",
     "changes":{0:[("kFF",0.35)], 1:[("kFF",0.20)], 2:[("kFF",0.30)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP H: kH fine-tuning (tight bracket around A1 best — acc focused)
    # Current A1: SC=1.60, Fish=1.25, GP=1.45
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-H1","desc":"kH fine — SC=1.65 Fish=1.20 GP=1.40",
     "changes":{0:[("kH",1.65)], 1:[("kH",1.20)], 2:[("kH",1.40)]}},
    {"id":"PIDFF-H2","desc":"kH fine — SC=1.55 Fish=1.30 GP=1.50",
     "changes":{0:[("kH",1.55)], 1:[("kH",1.30)], 2:[("kH",1.50)]}},
    {"id":"PIDFF-H3","desc":"kH fine — SC=1.70 Fish=1.15 GP=1.35",
     "changes":{0:[("kH",1.70)], 1:[("kH",1.15)], 2:[("kH",1.35)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP I: kCT tuning (cross-track error weight — affects acc)
    # Fish already has kCT=0.50 from A1. SC/GP using default (unknown — test here).
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-I1","desc":"kCT reduce SC/GP — SC=0.50 GP=0.45",
     "changes":{0:[("kCT",0.50)], 2:[("kCT",0.45)]}},
    {"id":"PIDFF-I2","desc":"kCT tune — SC=0.55 GP=0.50 (match Fish)",
     "changes":{0:[("kCT",0.55)], 2:[("kCT",0.50)]}},
    {"id":"PIDFF-I3","desc":"kCT stronger — SC=0.70 GP=0.65",
     "changes":{0:[("kCT",0.70)], 2:[("kCT",0.65)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP J: Grand combos — maxSteerStep + throttleAlpha + kFF together
    # Stacks best smooth improvements from E, F, G groups simultaneously.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-J1","desc":"Smooth combo — SC: step=0.05/alpha=0.80/kFF=0.20 | Fish: step=0.05/alpha=0.70/kFF=0.10 | GP: step=0.05/alpha=0.75/kFF=0.20",
     "changes":{
         0:[("maxSteerStep",0.05),("throttleAlpha",0.80),("kFF",0.20)],
         1:[("maxSteerStep",0.05),("throttleAlpha",0.70),("kFF",0.10)],
         2:[("maxSteerStep",0.05),("throttleAlpha",0.75),("kFF",0.20)]}},
    {"id":"PIDFF-J2","desc":"Smooth combo aggressive — SC: step=0.04/alpha=0.85/kFF=0.25 | Fish: step=0.04/alpha=0.75/kFF=0.15 | GP: step=0.04/alpha=0.80/kFF=0.25",
     "changes":{
         0:[("maxSteerStep",0.04),("throttleAlpha",0.85),("kFF",0.25)],
         1:[("maxSteerStep",0.04),("throttleAlpha",0.75),("kFF",0.15)],
         2:[("maxSteerStep",0.04),("throttleAlpha",0.80),("kFF",0.25)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP K: kPH fine-tuning (proportional heading error weight)
    # Current: SC=0.15, Fish=0.06, GP=0.05. kPH damps heading oscillation.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-K1","desc":"kPH lower — SC=0.12 Fish=0.05 GP=0.04 (less heading damping, faster correction)",
     "changes":{0:[("kPH",0.12)], 1:[("kPH",0.05)], 2:[("kPH",0.04)]}},
    {"id":"PIDFF-K2","desc":"kPH higher — SC=0.18 Fish=0.07 GP=0.06 (more damping, less oscillation)",
     "changes":{0:[("kPH",0.18)], 1:[("kPH",0.07)], 2:[("kPH",0.06)]}},
    {"id":"PIDFF-K3","desc":"kPH wider bracket — SC=0.20 Fish=0.08 GP=0.07",
     "changes":{0:[("kPH",0.20)], 1:[("kPH",0.08)], 2:[("kPH",0.07)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP L: kTurnSlow fine-tuning (speed reduction at sharp turns)
    # Current: SC=0.55, Fish=0.60, GP=default. Controls slowdown before corners.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-L1","desc":"kTurnSlow down — SC=0.50 Fish=0.55 GP=0.50 (slightly faster in corners)",
     "changes":{0:[("kTurnSlow",0.50)], 1:[("kTurnSlow",0.55)], 2:[("kTurnSlow",0.50)]}},
    {"id":"PIDFF-L2","desc":"kTurnSlow up — SC=0.60 Fish=0.65 GP=0.55 (more slowdown at corners = better acc)",
     "changes":{0:[("kTurnSlow",0.60)], 1:[("kTurnSlow",0.65)], 2:[("kTurnSlow",0.55)]}},
    {"id":"PIDFF-L3","desc":"kTurnSlow higher — SC=0.65 Fish=0.70 GP=0.60",
     "changes":{0:[("kTurnSlow",0.65)], 1:[("kTurnSlow",0.70)], 2:[("kTurnSlow",0.60)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP M: betaHeading/betaSpeed (path blend vs heading blend)
    # betaHeading=0.25 on SC/GP — how much heading error vs cross-track is weighted.
    # betaSpeed=0.10 on Fish — how much speed affects correction.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-M1","desc":"betaHeading lower — SC=0.20 GP=0.20 (more cross-track, less heading)",
     "changes":{0:[("betaHeading",0.20)], 2:[("betaHeading",0.20)]}},
    {"id":"PIDFF-M2","desc":"betaHeading higher — SC=0.30 GP=0.30 (more heading influence)",
     "changes":{0:[("betaHeading",0.30)], 2:[("betaHeading",0.30)]}},
    {"id":"PIDFF-M3","desc":"betaSpeed Fish — Fish=0.12 (slightly more speed influence on Fish correction)",
     "changes":{1:[("betaSpeed",0.12)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP N: steeringScale tuning (Fish/GP steering authority)
    # Fish=0.57, GP=0.50 currently. Affects how aggressively steering is applied.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-N1","desc":"steeringScale — Fish=0.55 GP=0.48 (slightly lower authority)",
     "changes":{1:[("fixedInputCalib.steeringScale",0.55)], 2:[("fixedInputCalib.steeringScale",0.48)]}},
    {"id":"PIDFF-N2","desc":"steeringScale — Fish=0.60 GP=0.52 (higher authority)",
     "changes":{1:[("fixedInputCalib.steeringScale",0.60)], 2:[("fixedInputCalib.steeringScale",0.52)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP O: Grand combos — best from K+L+M stacked
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-O1","desc":"Combo kPH+kTurnSlow — SC: kPH=0.18/kTurnSlow=0.60 | Fish: kPH=0.07/kTurnSlow=0.65 | GP: kPH=0.06/kTurnSlow=0.55",
     "changes":{
         0:[("kPH",0.18),("kTurnSlow",0.60)],
         1:[("kPH",0.07),("kTurnSlow",0.65)],
         2:[("kPH",0.06),("kTurnSlow",0.55)]}},
    {"id":"PIDFF-O2","desc":"Full combo — kPH+kTurnSlow+betaHeading best per track",
     "changes":{
         0:[("kPH",0.18),("kTurnSlow",0.60),("betaHeading",0.30)],
         1:[("kPH",0.07),("kTurnSlow",0.65),("betaSpeed",0.12)],
         2:[("kPH",0.06),("kTurnSlow",0.55),("betaHeading",0.30)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP P: lookaheadScale per track — CRITICAL UNTESTED LEVER
    # Default: 1.0 for SC and Fish. GP already at 0.95 and that's the BEST track.
    # Lower lookaheadScale = robot focuses on path closer ahead = better at tight curves.
    # This could be the biggest remaining gain — 10-15 pts per track.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-P1","desc":"lookaheadScale — SC=0.90 Fish=0.90 GP=0.90 (all more reactive)",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.90)],
                1:[("fixedInputCalib.lookaheadScale",0.90)],
                2:[("fixedInputCalib.lookaheadScale",0.90)]}},
    {"id":"PIDFF-P2","desc":"lookaheadScale — SC=0.85 Fish=0.85 GP=0.85 (very reactive)",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.85)],
                1:[("fixedInputCalib.lookaheadScale",0.85)],
                2:[("fixedInputCalib.lookaheadScale",0.85)]}},
    {"id":"PIDFF-P3","desc":"lookaheadScale asymmetric — SC=0.90 Fish=0.85 GP=0.90 (Fish tightest)",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.90)],
                1:[("fixedInputCalib.lookaheadScale",0.85)],
                2:[("fixedInputCalib.lookaheadScale",0.90)]}},
    {"id":"PIDFF-P4","desc":"lookaheadScale aggressive — SC=0.80 Fish=0.80 GP=0.80 (very close focus)",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.80)],
                1:[("fixedInputCalib.lookaheadScale",0.80)],
                2:[("fixedInputCalib.lookaheadScale",0.80)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP Q: Fish vMaxCap reduction — Fish runs at 6.0 (full speed, UNTESTED)
    # Slower = more time to correct = better acc especially at bowtie crossing.
    # SC already at 5.0 (best). GP at 5.5. Fish at 6.0 is the outlier.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-Q1","desc":"Fish vMaxCap down — Fish=5.50 (from 6.0, more precise at bowtie)",
     "changes":{1:[("fixedInputCalib.vMaxCap",5.50)]}},
    {"id":"PIDFF-Q2","desc":"Fish vMaxCap down — Fish=5.00 (match SC speed profile)",
     "changes":{1:[("fixedInputCalib.vMaxCap",5.00)]}},
    {"id":"PIDFF-Q3","desc":"Fish vMaxCap down — Fish=4.50 (aggressive slowdown)",
     "changes":{1:[("fixedInputCalib.vMaxCap",4.50)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP R: Remaining defaults — GP throttleAlpha, Fish betaHeading, kV
    # GP uses throttleAlpha=0.60 (default!), SC has 0.75 which is much smoother.
    # Fish uses betaHeading=0.30 (default!), SC/GP use 0.25.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-R1","desc":"GP throttleAlpha — GP=0.70 (from 0.60 default, smoother speed profile)",
     "changes":{2:[("throttleAlpha",0.70)]}},
    {"id":"PIDFF-R2","desc":"GP throttleAlpha — GP=0.75 (match SC level)",
     "changes":{2:[("throttleAlpha",0.75)]}},
    {"id":"PIDFF-R3","desc":"Fish betaHeading — Fish=0.25 (from 0.30 default, less heading filtering)",
     "changes":{1:[("betaHeading",0.25)]}},
    {"id":"PIDFF-R4","desc":"Fish+GP kV — Fish=1.00 GP=1.00 (from 0.90 default, more velocity authority)",
     "changes":{1:[("kV",1.00)], 2:[("kV",1.00)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP S: Grand combos — best P+Q+R stacked per track
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-S3","desc":"Combo lookahead+Fish vMaxCap — SC: la=0.90 | Fish: la=0.85/vMax=5.5 | GP: la=0.90/alpha=0.70",
     "changes":{
         0:[("fixedInputCalib.lookaheadScale",0.90)],
         1:[("fixedInputCalib.lookaheadScale",0.85),("fixedInputCalib.vMaxCap",5.50)],
         2:[("fixedInputCalib.lookaheadScale",0.90),("throttleAlpha",0.70)]}},
    {"id":"PIDFF-S4","desc":"Full best combo — all untested defaults fixed per track",
     "changes":{
         0:[("fixedInputCalib.lookaheadScale",0.90)],
         1:[("fixedInputCalib.lookaheadScale",0.85),("fixedInputCalib.vMaxCap",5.00),("betaHeading",0.25),("kV",1.00)],
         2:[("fixedInputCalib.lookaheadScale",0.90),("throttleAlpha",0.75),("kV",1.00)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # ROUND 4: More targeted experiments after learning:
    #   - SC: lookaheadScale=0.80 is a big win (+7 acc), but 2 smooth pts lost
    #   - Fish: la lower is bad; la=1.0 default is best; N2 steeringScale=0.60 restored
    #   - GP: la=0.95 already set; mostly untested for other params
    # ═══════════════════════════════════════════════════════════════════════════

    # GROUP T: SC refinement — push SC from 885 toward 890+
    # SC current: la=0.80, kH=1.55. Try kH adjustments and smooth recovery.
    {"id":"PIDFF-T1","desc":"SC kH=1.50 — slightly less heading gain with la=0.80 (reduce oscillation)",
     "changes":{0:[("kH",1.50)]}},
    {"id":"PIDFF-T2","desc":"SC kH=1.60 — more heading gain (more aggressive correction)",
     "changes":{0:[("kH",1.60)]}},
    {"id":"PIDFF-T3","desc":"SC betaHeading=0.30 — more heading blend (recover lost smooth pts)",
     "changes":{0:[("betaHeading",0.30)]}},
    {"id":"PIDFF-T4","desc":"SC la=0.75 — push lookahead even lower (can we get 887+ acc?)",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.75)]}},
    {"id":"PIDFF-T5","desc":"SC kTurnSlow=0.60 (from 0.55) — slower in turns for better acc",
     "changes":{0:[("kTurnSlow",0.60)]}},

    # GROUP U: GP-only experiments (GP has 31-pt acc gap, almost untested solo)
    {"id":"PIDFF-U1","desc":"GP la=0.90 (from 0.95) — solo GP lookahead test",
     "changes":{2:[("fixedInputCalib.lookaheadScale",0.90)]}},
    {"id":"PIDFF-U2","desc":"GP kH=1.50 (from 1.45) — more heading gain",
     "changes":{2:[("kH",1.50)]}},
    {"id":"PIDFF-U3","desc":"GP kH=1.40 (from 1.45) — less heading gain",
     "changes":{2:[("kH",1.40)]}},
    {"id":"PIDFF-U4","desc":"GP kCT=0.50 (from 0.60 default) — less cross-track correction",
     "changes":{2:[("kCT",0.50)]}},
    {"id":"PIDFF-U5","desc":"GP throttleAlpha=0.70 alone — smooth speed profile for GP",
     "changes":{2:[("throttleAlpha",0.70)]}},

    # GROUP V: Fish targeted experiments (Fish has 32-pt acc gap — hardest track)
    # All run with correct base: fixedInputCalib.steeringScale=0.60 now restored
    {"id":"PIDFF-V1","desc":"Fish vMaxCap=5.50 — re-test with correct base (steeringScale=0.60 restored)",
     "changes":{1:[("fixedInputCalib.vMaxCap",5.50)]}},
    {"id":"PIDFF-V2","desc":"Fish vMaxCap=5.00 — re-test with correct base",
     "changes":{1:[("fixedInputCalib.vMaxCap",5.00)]}},
    {"id":"PIDFF-V3","desc":"Fish lookaheadScale=1.05 — try MORE lookahead (not less) for bowtie",
     "changes":{1:[("fixedInputCalib.lookaheadScale",1.05)]}},
    {"id":"PIDFF-V4","desc":"Fish lookaheadScale=1.10 — even more lookahead",
     "changes":{1:[("fixedInputCalib.lookaheadScale",1.10)]}},
    {"id":"PIDFF-V5","desc":"Fish kH=1.15 (from 1.25) — less heading gain at bowtie",
     "changes":{1:[("kH",1.15)]}},
    {"id":"PIDFF-V6","desc":"Fish kH=1.35 (from 1.25) — more heading gain",
     "changes":{1:[("kH",1.35)]}},
    {"id":"PIDFF-V7","desc":"Fish alphaOffset=-0.10 (from default -0.08) — align with SC/GP",
     "changes":{1:[("fixedInputCalib.alphaOffset",-0.10)]}},

    # GROUP W: Grand combos of round 4 winners
    {"id":"PIDFF-W1","desc":"SC kH=1.60+betaH=0.30 + GP kH=1.50+la=0.90 — both heading-up combos",
     "changes":{0:[("kH",1.60),("betaHeading",0.30)],
                2:[("kH",1.50),("fixedInputCalib.lookaheadScale",0.90)]}},
    {"id":"PIDFF-W2","desc":"Fish vMaxCap=5.5+la=1.05 combo — slower+further lookahead for bowtie",
     "changes":{1:[("fixedInputCalib.vMaxCap",5.50),("fixedInputCalib.lookaheadScale",1.05)]}},
    {"id":"PIDFF-W3","desc":"All-track: SC la=0.75+kH=1.60 | Fish vMaxCap=5.5 | GP la=0.90+kH=1.50",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.75),("kH",1.60)],
                1:[("fixedInputCalib.vMaxCap",5.50)],
                2:[("fixedInputCalib.lookaheadScale",0.90),("kH",1.50)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP X: SC refinement — push past W1 KEEP (kH=1.60, betaH=0.30, la=0.80)
    # Lessons: la=0.75 is WORSE (-1 acc). Focus on other levers.
    # Headroom: 12 acc + 29 smooth = 41 pts
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-X1","desc":"SC kH=1.65 — push heading gain above W1's 1.60 (never tested alone)",
     "changes":{0:[("kH",1.65)]}},
    {"id":"PIDFF-X2","desc":"SC betaHeading=0.35 — more heading filter (from 0.30, targets smooth)",
     "changes":{0:[("betaHeading",0.35)]}},
    {"id":"PIDFF-X3","desc":"SC maxSteerStep=0.05 — tighter rate limit (from 0.06, directly lifts smooth score)",
     "changes":{0:[("maxSteerStep",0.05)]}},
    {"id":"PIDFF-X4","desc":"SC kTurnSlow=0.50 — slow more in turns (from 0.55, may improve apex acc)",
     "changes":{0:[("kTurnSlow",0.50)]}},
    {"id":"PIDFF-X5","desc":"SC throttleAlpha=0.80 — more speed smoothing (from 0.75)",
     "changes":{0:[("throttleAlpha",0.80)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP Y: Fish refinement — explore what's left after la/kH/vMaxCap maxed
    # Lessons: la=1.05 optimal, la=1.10 worse, kH=1.35 tied (sm-1), kH=1.15 worse,
    #   vMaxCap=5.5 worse, alphaOffset=-0.10 worse. betaHeading=0.35 already in state.
    # Headroom: 30 acc + 22 smooth = 52 pts
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-Y1","desc":"Fish kH=1.30 — slight heading bump from 1.25 (isolated; H2 only tested combined)",
     "changes":{1:[("kH",1.30)]}},
    {"id":"PIDFF-Y2","desc":"Fish betaHeading=0.40 — strong heading filter for bowtie stability",
     "changes":{1:[("betaHeading",0.40)]}},
    {"id":"PIDFF-Y3","desc":"Fish steeringScale=0.55 — slightly less steering output (from 0.57 top-level)",
     "changes":{1:[("steeringScale",0.55)]}},
    {"id":"PIDFF-Y4","desc":"Fish kTurnSlow=0.55 — speed control at turns (from 0.60, untested)",
     "changes":{1:[("kTurnSlow",0.55)]}},
    {"id":"PIDFF-Y5","desc":"Fish betaSpeed=0.15 — more speed smoothing at bowtie (from 0.10)",
     "changes":{1:[("betaSpeed",0.15)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP Z: GP refinement — all round 4 GP tests (kH/la/kCT/throttle) failed
    # Try different levers: betaHeading, kV, maxSteerStep, vMaxCap, kPH
    # Headroom: 31 acc + 24 smooth = 55 pts
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-Z1","desc":"GP betaHeading=0.30 — more heading filter (from 0.25, untested)",
     "changes":{2:[("betaHeading",0.30)]}},
    {"id":"PIDFF-Z2","desc":"GP kV=1.00 — add velocity authority (from 0.90 default, like SC)",
     "changes":{2:[("kV",1.00)]}},
    {"id":"PIDFF-Z3","desc":"GP maxSteerStep=0.06 — tighter rate limit (from 0.07, lifts smooth)",
     "changes":{2:[("maxSteerStep",0.06)]}},
    {"id":"PIDFF-Z4","desc":"GP vMaxCap=5.0 — slower at GP corners (from 5.5)",
     "changes":{2:[("fixedInputCalib.vMaxCap",5.0)]}},
    {"id":"PIDFF-Z5","desc":"GP kPH=0.10 — more projected heading (from 0.05)",
     "changes":{2:[("kPH",0.10)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP AA: Targeted single-track tests + combos (replacing failed X1/X2 ideas)
    # AA1/AA2/AA3: isolated Fish levers (betaH=0.35 already in state, kH/kCT/kPH untested)
    # AA4/AA5: GP+All-track combos
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-AA1","desc":"Fish kCT=0.45 — reduce cross-track overcorrection at bowtie (from 0.50)",
     "changes":{1:[("kCT",0.45)]}},
    {"id":"PIDFF-AA2","desc":"Fish kPH=0.08 — more projected heading for bowtie (from 0.06, isolated)",
     "changes":{1:[("kPH",0.08)]}},
    {"id":"PIDFF-AA3","desc":"Fish kH=1.30+betaSpeed=0.15 — double Fish: more heading + speed smoothing",
     "changes":{1:[("kH",1.30),("betaSpeed",0.15)]}},
    {"id":"PIDFF-AA4","desc":"GP betaH=0.30+kV=1.00 — GP double: heading+velocity",
     "changes":{2:[("betaHeading",0.30),("kV",1.00)]}},
    {"id":"PIDFF-AA5","desc":"GP betaH=0.30+maxSteerStep=0.06 — GP double smooth push (Z1+Z3 combo)",
     "changes":{2:[("betaHeading",0.30),("maxSteerStep",0.06)]}},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP AB: New levers — untested parameters and late-round combos
    # Focus: Fish hardware scale, GP speed profile, SC kPH, grand combo
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"PIDFF-AB1","desc":"Fish fixedInputCalib.steeringScale=0.55 — tighter hardware output (from 0.60)",
     "changes":{1:[("fixedInputCalib.steeringScale",0.55)]}},
    {"id":"PIDFF-AB2","desc":"GP betaSpeed=0.15 — more speed smoothing at GP curves (from 0.10 default, untested)",
     "changes":{2:[("betaSpeed",0.15)]}},
    {"id":"PIDFF-AB3","desc":"GP throttleAlpha=0.75 — isolated GP speed alpha (from 0.60 default; R2 rejected combined)",
     "changes":{2:[("throttleAlpha",0.75)]}},
    {"id":"PIDFF-AB4","desc":"SC kPH=0.20 — more projected heading for SC (from 0.15; K3 tested combined, not isolated)",
     "changes":{0:[("kPH",0.20)]}},
    {"id":"PIDFF-AB5","desc":"Fish kV=1.00 — more velocity authority at bowtie (from 0.90; R4 tested Fish+GP together)",
     "changes":{1:[("kV",1.00)]}},
    {"id":"PIDFF-AB6","desc":"Fish bypassMinScale=0.70 — tighter bowtie bypass threshold (from 0.65)",
     "changes":{1:[("bypassMinScale",0.70)]}},
    {"id":"PIDFF-AB7","desc":"Grand combo: Fish kH=1.30+kCT=0.45+steeringScale=0.55 | GP betaH=0.30+maxSteerStep=0.06+kV=1.00",
     "changes":{
         1:[("kH",1.30),("kCT",0.45),("fixedInputCalib.steeringScale",0.55)],
         2:[("betaHeading",0.30),("maxSteerStep",0.06),("kV",1.00)]}},

    # ══════════════════════════════════════════════════════════════════════════════════
    # ROUND 6 — COMPREHENSIVE SWEEP: all unexplored params (kFF, kIH, betaPos,
    #   betaSpeed, kCT, kTurnSlow, maxSteerStep, vMaxScale, alphaOffset, vMin,
    #   turnRef, vSoft, ffLookaheadDist, ffBrakeGain, lookaheadCurvGain)
    # Baseline going in: SC=887/373 Fish=870/378 GP=870/376  total=7054
    # ══════════════════════════════════════════════════════════════════════════════════

    # ── GROUP AC: kFF per-track sweep — BUILT-IN, NEVER ENABLED, highest priority! ──
    {"id":"PIDFF-AC1","desc":"SC kFF=0.20 — FIRST ever test of curvature feedforward on SC (built-in feature, always off!)",
     "changes":{0:[("kFF",0.20)]}},
    {"id":"PIDFF-AC2","desc":"SC kFF=0.30 — stronger curvature FF for SC S-curves",
     "changes":{0:[("kFF",0.30)]}},
    {"id":"PIDFF-AC3","desc":"SC kFF=0.50 — aggressive FF for SC (upper range)",
     "changes":{0:[("kFF",0.50)]}},
    {"id":"PIDFF-AC4","desc":"Fish kFF=0.20 — FIRST test of curvature FF on Fish bowtie",
     "changes":{1:[("kFF",0.20)]}},
    {"id":"PIDFF-AC5","desc":"Fish kFF=0.30 — stronger curvature FF for Fish",
     "changes":{1:[("kFF",0.30)]}},
    {"id":"PIDFF-AC6","desc":"GP kFF=0.20 — FIRST test of curvature FF on GP tight corners",
     "changes":{2:[("kFF",0.20)]}},
    {"id":"PIDFF-AC7","desc":"GP kFF=0.30 — stronger curvature FF for GP",
     "changes":{2:[("kFF",0.30)]}},
    {"id":"PIDFF-AC8","desc":"GP kFF=0.50 — aggressive FF for GP",
     "changes":{2:[("kFF",0.50)]}},

    # ── GROUP AD: kIH integral heading — BUILT-IN, NEVER ENABLED ────────────────────
    {"id":"PIDFF-AD1","desc":"SC kIH=0.02 — tiny integral to eliminate SC steady-state heading drift",
     "changes":{0:[("kIH",0.02)]}},
    {"id":"PIDFF-AD2","desc":"SC kIH=0.05 — stronger integral for SC",
     "changes":{0:[("kIH",0.05)]}},
    {"id":"PIDFF-AD3","desc":"Fish kIH=0.02 — integral for Fish bowtie heading errors",
     "changes":{1:[("kIH",0.02)]}},
    {"id":"PIDFF-AD4","desc":"GP kIH=0.02 — integral for GP heading (GP has most systematic drift)",
     "changes":{2:[("kIH",0.02)]}},
    {"id":"PIDFF-AD5","desc":"GP kIH=0.05 — stronger integral for GP",
     "changes":{2:[("kIH",0.05)]}},
    {"id":"PIDFF-AD6","desc":"All-track kIH=0.02 — integral across all 3 tracks simultaneously",
     "changes":{0:[("kIH",0.02)], 1:[("kIH",0.02)], 2:[("kIH",0.02)]}},

    # ── GROUP AE: betaPos — EMA on position estimate, NEVER tested per-track! ────────
    # Lower=more responsive, Higher=smoother. Default=0.20.
    {"id":"PIDFF-AE1","desc":"SC betaPos=0.15 — more responsive position tracking on SC (default 0.20)",
     "changes":{0:[("betaPos",0.15)]}},
    {"id":"PIDFF-AE2","desc":"SC betaPos=0.25 — smoother position tracking on SC",
     "changes":{0:[("betaPos",0.25)]}},
    {"id":"PIDFF-AE3","desc":"SC betaPos=0.10 — very responsive position (less lag on SC curves)",
     "changes":{0:[("betaPos",0.10)]}},
    {"id":"PIDFF-AE4","desc":"Fish betaPos=0.15 — more responsive position for bowtie transitions",
     "changes":{1:[("betaPos",0.15)]}},
    {"id":"PIDFF-AE5","desc":"Fish betaPos=0.25 — smoother position tracking for Fish",
     "changes":{1:[("betaPos",0.25)]}},
    {"id":"PIDFF-AE6","desc":"GP betaPos=0.15 — more responsive position for GP corners",
     "changes":{2:[("betaPos",0.15)]}},

    # ── GROUP AF: betaSpeed — EMA on speed estimate, largely untested ────────────────
    # Default=0.10. Lower=more responsive to actual speed. Higher=smoother speed est.
    {"id":"PIDFF-AF1","desc":"SC betaSpeed=0.15 — more speed smoothing on SC (never tested for SC)",
     "changes":{0:[("betaSpeed",0.15)]}},
    {"id":"PIDFF-AF2","desc":"SC betaSpeed=0.08 — faster speed response on SC",
     "changes":{0:[("betaSpeed",0.08)]}},
    {"id":"PIDFF-AF3","desc":"Fish betaSpeed=0.08 — faster speed response for Fish bowtie (currently 0.10)",
     "changes":{1:[("betaSpeed",0.08)]}},
    {"id":"PIDFF-AF4","desc":"GP betaSpeed=0.15 — more speed smoothing for GP",
     "changes":{2:[("betaSpeed",0.15)]}},

    # ── GROUP AG: kCT per-track — SC NEVER changed (locked at 0.60!), GP NEVER isolated
    {"id":"PIDFF-AG1","desc":"SC kCT=0.55 — cross-track gain (NEVER changed from 0.60 on SC in all experiments!)",
     "changes":{0:[("kCT",0.55)]}},
    {"id":"PIDFF-AG2","desc":"SC kCT=0.50 — lower cross-track for SC (less aggressive CT correction)",
     "changes":{0:[("kCT",0.50)]}},
    {"id":"PIDFF-AG3","desc":"SC kCT=0.65 — higher cross-track for SC (more CT correction)",
     "changes":{0:[("kCT",0.65)]}},
    {"id":"PIDFF-AG4","desc":"GP kCT=0.55 — cross-track gain NEVER isolated for GP (only tested in bad combos)",
     "changes":{2:[("kCT",0.55)]}},
    {"id":"PIDFF-AG5","desc":"GP kCT=0.50 — lower cross-track for GP",
     "changes":{2:[("kCT",0.50)]}},
    {"id":"PIDFF-AG6","desc":"GP kCT=0.65 — higher cross-track for GP",
     "changes":{2:[("kCT",0.65)]}},

    # ── GROUP AH: kTurnSlow (GP NEVER tested!), vMin (NEVER tested), turnRef ─────────
    {"id":"PIDFF-AH1","desc":"GP kTurnSlow=0.45 — slow more at GP turns (NEVER tested for GP; default 0.50)",
     "changes":{2:[("kTurnSlow",0.45)]}},
    {"id":"PIDFF-AH2","desc":"GP kTurnSlow=0.40 — even slower at GP turns",
     "changes":{2:[("kTurnSlow",0.40)]}},
    {"id":"PIDFF-AH3","desc":"GP kTurnSlow=0.55 — slightly faster at GP turns",
     "changes":{2:[("kTurnSlow",0.55)]}},
    {"id":"PIDFF-AH4","desc":"SC vMin=0.30 — lower min speed on SC (robot slows more at tight S-curves, default 0.35)",
     "changes":{0:[("vMin",0.30)]}},
    {"id":"PIDFF-AH5","desc":"GP vMin=0.30 — lower min speed on GP corners",
     "changes":{2:[("vMin",0.30)]}},
    {"id":"PIDFF-AH6","desc":"SC turnRef=0.9 — tighten turn threshold (default 1.1; affects kTurnSlow activation)",
     "changes":{0:[("turnRef",0.9)]}},

    # ── GROUP AI: maxSteerStep (Fish+GP NEVER tested!), Fish kH low range ────────────
    {"id":"PIDFF-AI1","desc":"Fish maxSteerStep=0.06 — smooth steering on Fish (only SC X3=0.05 tested; Fish default 0.07)",
     "changes":{1:[("maxSteerStep",0.06)]}},
    {"id":"PIDFF-AI2","desc":"Fish maxSteerStep=0.05 — very tight steering on Fish (same as SC X3 KEEP)",
     "changes":{1:[("maxSteerStep",0.05)]}},
    {"id":"PIDFF-AI3","desc":"GP maxSteerStep=0.06 — smooth steering on GP corners (NEVER tested for GP)",
     "changes":{2:[("maxSteerStep",0.06)]}},
    {"id":"PIDFF-AI4","desc":"Fish kH=1.20 — heading gain below current 1.25 (reduce bowtie oscillation)",
     "changes":{1:[("kH",1.20)]}},
    {"id":"PIDFF-AI5","desc":"SC kH=1.55 — fine-grain between 1.50 (T1) and 1.60 (W1 KEEP)",
     "changes":{0:[("kH",1.55)]}},
    {"id":"PIDFF-AI6","desc":"SC kH=1.65 — push above current best 1.60",
     "changes":{0:[("kH",1.65)]}},

    # ── GROUP AJ: fixedInputCalib — vMaxScale (NEVER tested!), alphaOffset Fish ──────
    # vMaxScale=relative multiplier on vMax, vMaxCap=absolute cap. Default vMaxScale=1.0.
    {"id":"PIDFF-AJ1","desc":"SC vMaxScale=0.95 — 5% speed reduction across SC (NEVER tested vMaxScale param!)",
     "changes":{0:[("fixedInputCalib.vMaxScale",0.95)]}},
    {"id":"PIDFF-AJ2","desc":"SC vMaxScale=0.90 — 10% speed reduction on SC",
     "changes":{0:[("fixedInputCalib.vMaxScale",0.90)]}},
    {"id":"PIDFF-AJ3","desc":"Fish vMaxScale=0.95 — 5% speed reduction on Fish",
     "changes":{1:[("fixedInputCalib.vMaxScale",0.95)]}},
    {"id":"PIDFF-AJ4","desc":"GP vMaxScale=0.95 — 5% speed reduction on GP",
     "changes":{2:[("fixedInputCalib.vMaxScale",0.95)]}},
    {"id":"PIDFF-AJ5","desc":"Fish alphaOffset=-0.05 — reduce Fish steering offset (never isolated; current=-0.08 default)",
     "changes":{1:[("fixedInputCalib.alphaOffset",-0.05)]}},
    {"id":"PIDFF-AJ6","desc":"Fish alphaOffset=-0.10 — increase Fish steering offset (same as SC+GP)",
     "changes":{1:[("fixedInputCalib.alphaOffset",-0.10)]}},
    {"id":"PIDFF-AJ7","desc":"GP vMaxCap=5.0 — slower speed cap on GP (from 5.5; tested Z4 but state was different)",
     "changes":{2:[("fixedInputCalib.vMaxCap",5.0)]}},
    {"id":"PIDFF-AJ8","desc":"Fish kTurnSlow=0.65 — allow faster speed at bowtie approach (from 0.60)",
     "changes":{1:[("kTurnSlow",0.65)]}},

    # ── GROUP AK: vSoft, FF-related params (ffLookaheadDist, ffBrakeGain, lookaheadCurvGain)
    {"id":"PIDFF-AK1","desc":"Fish vSoft=0.70 — lower soft speed limit on Fish (default 0.80; Fish already fast at acc=870)",
     "changes":{1:[("vSoft",0.70)]}},
    {"id":"PIDFF-AK2","desc":"SC vSoft=0.70 — lower soft limit on SC for smoother corner entry",
     "changes":{0:[("vSoft",0.70)]}},
    {"id":"PIDFF-AK3","desc":"SC lookaheadCurvGain=0.3 — stronger lookahead reduction in tight curves (default 0.5)",
     "changes":{0:[("lookaheadCurvGain",0.3)]}},
    {"id":"PIDFF-AK4","desc":"SC lookaheadCurvGain=0.7 — weaker lookahead reduction in curves",
     "changes":{0:[("lookaheadCurvGain",0.7)]}},
    {"id":"PIDFF-AK5","desc":"SC kFF=0.20+ffLookaheadDist=6.0 — SC FF with shorter lookahead (default 8.0)",
     "changes":{0:[("kFF",0.20),("ffLookaheadDist",6.0)]}},
    {"id":"PIDFF-AK6","desc":"GP kFF=0.20+ffLookaheadDist=6.0 — GP FF with shorter lookahead for tight corners",
     "changes":{2:[("kFF",0.20),("ffLookaheadDist",6.0)]}},
    {"id":"PIDFF-AK7","desc":"SC kFF=0.20+ffBrakeGain=0.5 — SC FF with stronger braking on curves (default 0.3)",
     "changes":{0:[("kFF",0.20),("ffBrakeGain",0.5)]}},
    {"id":"PIDFF-AK8","desc":"GP kFF=0.20+ffBrakeGain=0.5 — GP FF with stronger braking on GP corners",
     "changes":{2:[("kFF",0.20),("ffBrakeGain",0.5)]}},

    # ── GROUP AL: betaHeading fine-tune + GP remaining explorations ──────────────────
    {"id":"PIDFF-AL1","desc":"GP betaHeading=0.35 — more heading smoothing on GP (from 0.30 AA4 KEEP)",
     "changes":{2:[("betaHeading",0.35)]}},
    {"id":"PIDFF-AL2","desc":"SC betaHeading=0.35 — more heading smoothing on SC (from 0.30 W1 KEEP)",
     "changes":{0:[("betaHeading",0.35)]}},
    {"id":"PIDFF-AL3","desc":"GP kH=1.40 — slightly lower GP heading gain (from 1.45)",
     "changes":{2:[("kH",1.40)]}},
    {"id":"PIDFF-AL4","desc":"Fish bypassMinScale=0.60 — tighter bypass threshold (0.65 current, 0.70 rejected AB6)",
     "changes":{1:[("bypassMinScale",0.60)]}},

    # ── GROUP AM: Smart combos — best isolated params paired together ─────────────────
    {"id":"PIDFF-AM1","desc":"SC kFF=0.20+kCT=0.55 — SC feedforward + tighter cross-track (top-2 SC unknowns)",
     "changes":{0:[("kFF",0.20),("kCT",0.55)]}},
    {"id":"PIDFF-AM2","desc":"SC kFF=0.20+kIH=0.02 — SC feedforward AND integral (both new features)",
     "changes":{0:[("kFF",0.20),("kIH",0.02)]}},
    {"id":"PIDFF-AM3","desc":"SC kFF=0.20+betaPos=0.15 — SC feedforward + more responsive position tracking",
     "changes":{0:[("kFF",0.20),("betaPos",0.15)]}},
    {"id":"PIDFF-AM4","desc":"GP kFF=0.20+kCT=0.55 — GP feedforward + cross-track (both never tested isolated for GP)",
     "changes":{2:[("kFF",0.20),("kCT",0.55)]}},
    {"id":"PIDFF-AM5","desc":"GP kFF=0.20+kTurnSlow=0.45 — GP anticipatory steer + slowdown at tight corners",
     "changes":{2:[("kFF",0.20),("kTurnSlow",0.45)]}},
    {"id":"PIDFF-AM6","desc":"GP kFF=0.20+kIH=0.02 — GP feedforward AND integral (most promising dual feature)",
     "changes":{2:[("kFF",0.20),("kIH",0.02)]}},
    {"id":"PIDFF-AM7","desc":"Fish kFF=0.20+maxSteerStep=0.06 — Fish FF + smoother steering",
     "changes":{1:[("kFF",0.20),("maxSteerStep",0.06)]}},
    {"id":"PIDFF-AM8","desc":"Fish kFF=0.20+kIH=0.02 — Fish feedforward AND integral",
     "changes":{1:[("kFF",0.20),("kIH",0.02)]}},
    {"id":"PIDFF-AM9","desc":"All-track kFF=0.20 — curvature FF on all 3 tracks simultaneously",
     "changes":{0:[("kFF",0.20)], 1:[("kFF",0.20)], 2:[("kFF",0.20)]}},
    {"id":"PIDFF-AM10","desc":"All-track kFF=0.20+kIH=0.02 — both built-in features enabled on all tracks (grand finale)",
     "changes":{0:[("kFF",0.20),("kIH",0.02)], 1:[("kFF",0.20),("kIH",0.02)], 2:[("kFF",0.20),("kIH",0.02)]}},

    # ── GROUP AN: kFF at small values — since 0.20+ hurts, try tiny doses ────────────
    {"id":"PIDFF-AN1","desc":"SC kFF=0.05 — tiny curvature FF on SC (0.20 hurt, try minimal dose)",
     "changes":{0:[("kFF",0.05)]}},
    {"id":"PIDFF-AN2","desc":"SC kFF=0.10 — small curvature FF on SC",
     "changes":{0:[("kFF",0.10)]}},
    {"id":"PIDFF-AN3","desc":"Fish kFF=0.05 — tiny FF on Fish (0.20 hurt badly, try minimal)",
     "changes":{1:[("kFF",0.05)]}},
    {"id":"PIDFF-AN4","desc":"Fish kFF=0.10 — small FF on Fish",
     "changes":{1:[("kFF",0.10)]}},
    {"id":"PIDFF-AN5","desc":"GP kFF=0.05 — tiny FF on GP",
     "changes":{2:[("kFF",0.05)]}},
    {"id":"PIDFF-AN6","desc":"GP kFF=0.10 — small FF on GP",
     "changes":{2:[("kFF",0.10)]}},
    {"id":"PIDFF-AN7","desc":"GP kFF=0.15 — medium-small FF on GP",
     "changes":{2:[("kFF",0.15)]}},

    # ── GROUP AO: kPH sweep per-track — projection heading, partially tested ─────────
    # SC=0.15, Fish=0.06, GP=0.05 current. Most tested only in combos.
    {"id":"PIDFF-AO1","desc":"SC kPH=0.10 — less projected heading for SC (from 0.15)",
     "changes":{0:[("kPH",0.10)]}},
    {"id":"PIDFF-AO2","desc":"SC kPH=0.20 — more projected heading for SC (AB4 was combo, not isolated)",
     "changes":{0:[("kPH",0.20)]}},
    {"id":"PIDFF-AO3","desc":"SC kPH=0.25 — strong projected heading for SC (universal default)",
     "changes":{0:[("kPH",0.25)]}},
    {"id":"PIDFF-AO4","desc":"Fish kPH=0.04 — less projected heading for Fish (from 0.06)",
     "changes":{1:[("kPH",0.04)]}},
    {"id":"PIDFF-AO5","desc":"Fish kPH=0.08 — more projected heading for Fish",
     "changes":{1:[("kPH",0.08)]}},
    {"id":"PIDFF-AO6","desc":"Fish kPH=0.10 — stronger projected heading for Fish",
     "changes":{1:[("kPH",0.10)]}},
    {"id":"PIDFF-AO7","desc":"GP kPH=0.03 — less projected heading for GP (from 0.05)",
     "changes":{2:[("kPH",0.03)]}},
    {"id":"PIDFF-AO8","desc":"GP kPH=0.08 — more projected heading for GP",
     "changes":{2:[("kPH",0.08)]}},
    {"id":"PIDFF-AO9","desc":"GP kPH=0.10 — stronger projected heading for GP",
     "changes":{2:[("kPH",0.10)]}},

    # ── GROUP AP: kV sweep — velocity authority, only extremes tested ─────────────────
    # SC=1.00(KEEP), Fish=0.90(default), GP=1.00(AA4 KEEP)
    {"id":"PIDFF-AP1","desc":"SC kV=0.95 — slightly lower velocity authority on SC (from 1.00)",
     "changes":{0:[("kV",0.95)]}},
    {"id":"PIDFF-AP2","desc":"SC kV=1.05 — higher velocity authority on SC",
     "changes":{0:[("kV",1.05)]}},
    {"id":"PIDFF-AP3","desc":"Fish kV=0.95 — slightly higher velocity authority for Fish (from 0.90 default)",
     "changes":{1:[("kV",0.95)]}},
    {"id":"PIDFF-AP4","desc":"Fish kV=1.00 — full velocity authority for Fish (AB5 was combo, retry isolated)",
     "changes":{1:[("kV",1.00)]}},
    {"id":"PIDFF-AP5","desc":"Fish kV=1.05 — above-unity velocity authority for Fish",
     "changes":{1:[("kV",1.05)]}},
    {"id":"PIDFF-AP6","desc":"GP kV=0.95 — slightly lower velocity authority on GP (from 1.00 AA4)",
     "changes":{2:[("kV",0.95)]}},

    # ── GROUP AQ: throttleAlpha sweep per-track — speed smoothing ─────────────────────
    # SC=0.75, Fish=0.70, GP=0.60 current
    {"id":"PIDFF-AQ1","desc":"SC throttleAlpha=0.70 — less speed smoothing on SC (from 0.75)",
     "changes":{0:[("throttleAlpha",0.70)]}},
    {"id":"PIDFF-AQ2","desc":"SC throttleAlpha=0.80 — more speed smoothing on SC",
     "changes":{0:[("throttleAlpha",0.80)]}},
    {"id":"PIDFF-AQ3","desc":"SC throttleAlpha=0.65 — much less speed smoothing on SC",
     "changes":{0:[("throttleAlpha",0.65)]}},
    {"id":"PIDFF-AQ4","desc":"Fish throttleAlpha=0.75 — more speed smoothing for Fish (from 0.70)",
     "changes":{1:[("throttleAlpha",0.75)]}},
    {"id":"PIDFF-AQ5","desc":"Fish throttleAlpha=0.65 — less speed smoothing for Fish",
     "changes":{1:[("throttleAlpha",0.65)]}},
    {"id":"PIDFF-AQ6","desc":"Fish throttleAlpha=0.60 — minimum speed smoothing for Fish",
     "changes":{1:[("throttleAlpha",0.60)]}},
    {"id":"PIDFF-AQ7","desc":"GP throttleAlpha=0.65 — slightly higher speed smoothing for GP (from 0.60; AB3=0.75 rejected)",
     "changes":{2:[("throttleAlpha",0.65)]}},
    {"id":"PIDFF-AQ8","desc":"GP throttleAlpha=0.70 — more speed smoothing for GP",
     "changes":{2:[("throttleAlpha",0.70)]}},

    # ── GROUP AR: fixedInputCalib.lookaheadScale fine-tuning ──────────────────────────
    # SC=0.80, Fish=1.05(KEEP), GP=0.95 current
    {"id":"PIDFF-AR1","desc":"SC lookaheadScale=0.75 — shorter lookahead on SC (from 0.80)",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.75)]}},
    {"id":"PIDFF-AR2","desc":"SC lookaheadScale=0.70 — even shorter lookahead on SC",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.70)]}},
    {"id":"PIDFF-AR3","desc":"SC lookaheadScale=0.85 — slightly longer lookahead on SC",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.85)]}},
    {"id":"PIDFF-AR4","desc":"Fish lookaheadScale=1.00 — shorter lookahead for Fish (from 1.05 V3 KEEP)",
     "changes":{1:[("fixedInputCalib.lookaheadScale",1.00)]}},
    {"id":"PIDFF-AR5","desc":"Fish lookaheadScale=1.10 — longer lookahead for Fish (V4=1.10 was different state)",
     "changes":{1:[("fixedInputCalib.lookaheadScale",1.10)]}},
    {"id":"PIDFF-AR6","desc":"Fish lookaheadScale=1.15 — much longer lookahead for Fish",
     "changes":{1:[("fixedInputCalib.lookaheadScale",1.15)]}},
    {"id":"PIDFF-AR7","desc":"GP lookaheadScale=0.90 — shorter lookahead for GP (from 0.95)",
     "changes":{2:[("fixedInputCalib.lookaheadScale",0.90)]}},
    {"id":"PIDFF-AR8","desc":"GP lookaheadScale=1.00 — longer lookahead for GP",
     "changes":{2:[("fixedInputCalib.lookaheadScale",1.00)]}},

    # ── GROUP AS: fixedInputCalib.steeringScale per-track ────────────────────────────
    # SC=default(~0.62), Fish=0.60, GP=0.50 current
    {"id":"PIDFF-AS1","desc":"SC steeringScale=0.60 — reduce SC steering scale (SC currently uses default ~0.62)",
     "changes":{0:[("fixedInputCalib.steeringScale",0.60)]}},
    {"id":"PIDFF-AS2","desc":"SC steeringScale=0.58 — stronger SC steering reduction",
     "changes":{0:[("fixedInputCalib.steeringScale",0.58)]}},
    {"id":"PIDFF-AS3","desc":"SC steeringScale=0.64 — slightly more steering on SC",
     "changes":{0:[("fixedInputCalib.steeringScale",0.64)]}},
    {"id":"PIDFF-AS4","desc":"Fish steeringScale=0.58 — less steering on Fish (from 0.60)",
     "changes":{1:[("fixedInputCalib.steeringScale",0.58)]}},
    {"id":"PIDFF-AS5","desc":"Fish steeringScale=0.62 — more steering on Fish (from 0.60)",
     "changes":{1:[("fixedInputCalib.steeringScale",0.62)]}},
    {"id":"PIDFF-AS6","desc":"GP steeringScale=0.48 — less steering on GP (from 0.50)",
     "changes":{2:[("fixedInputCalib.steeringScale",0.48)]}},
    {"id":"PIDFF-AS7","desc":"GP steeringScale=0.52 — more steering on GP (from 0.50)",
     "changes":{2:[("fixedInputCalib.steeringScale",0.52)]}},

    # ── GROUP AT: kH wider sweep — fine-grain all tracks ─────────────────────────────
    # SC=1.60, Fish=1.25, GP=1.45 current
    {"id":"PIDFF-AT1","desc":"SC kH=1.70 — try universal default heading gain on SC (was best before W1)",
     "changes":{0:[("kH",1.70)]}},
    {"id":"PIDFF-AT2","desc":"SC kH=1.45 — much lower heading gain on SC",
     "changes":{0:[("kH",1.45)]}},
    {"id":"PIDFF-AT3","desc":"SC kH=1.50 — T1 KEEP value (W1 improved to 1.60 but worth re-verifying alone)",
     "changes":{0:[("kH",1.50)]}},
    {"id":"PIDFF-AT4","desc":"Fish kH=1.30 — higher heading gain for Fish (from 1.25)",
     "changes":{1:[("kH",1.30)]}},
    {"id":"PIDFF-AT5","desc":"Fish kH=1.15 — very low heading gain for Fish (below 1.20)",
     "changes":{1:[("kH",1.15)]}},
    {"id":"PIDFF-AT6","desc":"GP kH=1.35 — lower heading gain for GP (below 1.40)",
     "changes":{2:[("kH",1.35)]}},
    {"id":"PIDFF-AT7","desc":"GP kH=1.50 — higher heading gain for GP (from 1.45)",
     "changes":{2:[("kH",1.50)]}},

    # ── GROUP AU: kTurnSlow wider sweep all tracks ────────────────────────────────────
    # SC=0.55, Fish=0.60, GP=0.50 current
    {"id":"PIDFF-AU1","desc":"SC kTurnSlow=0.50 — slower at SC S-curves (from 0.55; default)",
     "changes":{0:[("kTurnSlow",0.50)]}},
    {"id":"PIDFF-AU2","desc":"SC kTurnSlow=0.45 — much slower at SC tight curves",
     "changes":{0:[("kTurnSlow",0.45)]}},
    {"id":"PIDFF-AU3","desc":"SC kTurnSlow=0.60 — faster at SC curves (from 0.55)",
     "changes":{0:[("kTurnSlow",0.60)]}},
    {"id":"PIDFF-AU4","desc":"Fish kTurnSlow=0.55 — slower at Fish bowtie (from 0.60)",
     "changes":{1:[("kTurnSlow",0.55)]}},
    {"id":"PIDFF-AU5","desc":"Fish kTurnSlow=0.70 — faster at Fish approach (above tested 0.65)",
     "changes":{1:[("kTurnSlow",0.70)]}},
    {"id":"PIDFF-AU6","desc":"GP kTurnSlow=0.35 — very slow at GP tight corners (from 0.50)",
     "changes":{2:[("kTurnSlow",0.35)]}},
    {"id":"PIDFF-AU7","desc":"GP kTurnSlow=0.60 — faster at GP turns (from 0.50)",
     "changes":{2:[("kTurnSlow",0.60)]}},

    # ── GROUP AV: lookahead speed params (kLookSpeed, lookaheadMin, lookaheadMax) ─────
    {"id":"PIDFF-AV1","desc":"SC kLookSpeed=0.15 — slower lookahead adaptation on SC (default 0.20)",
     "changes":{0:[("kLookSpeed",0.15)]}},
    {"id":"PIDFF-AV2","desc":"SC kLookSpeed=0.25 — faster lookahead adaptation on SC",
     "changes":{0:[("kLookSpeed",0.25)]}},
    {"id":"PIDFF-AV3","desc":"Fish kLookSpeed=0.15 — slower lookahead adaptation for Fish",
     "changes":{1:[("kLookSpeed",0.15)]}},
    {"id":"PIDFF-AV4","desc":"GP kLookSpeed=0.15 — slower lookahead adaptation for GP",
     "changes":{2:[("kLookSpeed",0.15)]}},
    {"id":"PIDFF-AV5","desc":"SC lookaheadMin=1.0 — shorter minimum lookahead on SC (default 1.2)",
     "changes":{0:[("lookaheadMin",1.0)]}},
    {"id":"PIDFF-AV6","desc":"SC lookaheadMax=4.0 — shorter max lookahead on SC (default 4.5)",
     "changes":{0:[("lookaheadMax",4.0)]}},

    # ── GROUP AW: Fish obstacle/bypass params (NEVER tuned!) ─────────────────────────
    {"id":"PIDFF-AW1","desc":"Fish bypassMaxScale=1.25 — tighter upper bypass scale on Fish (from 1.35 default)",
     "changes":{1:[("bypassMaxScale",1.25)]}},
    {"id":"PIDFF-AW2","desc":"Fish bypassMaxScale=1.45 — wider upper bypass scale on Fish",
     "changes":{1:[("bypassMaxScale",1.45)]}},
    {"id":"PIDFF-AW3","desc":"Fish corridorHalfWidth=1.0 — tighter obstacle corridor on Fish (default 1.2)",
     "changes":{1:[("corridorHalfWidth",1.0)]}},
    {"id":"PIDFF-AW4","desc":"Fish corridorHalfWidth=1.4 — wider obstacle corridor on Fish",
     "changes":{1:[("corridorHalfWidth",1.4)]}},
    {"id":"PIDFF-AW5","desc":"GP corridorHalfWidth=1.0 — tighter obstacle corridor on GP",
     "changes":{2:[("corridorHalfWidth",1.0)]}},
    {"id":"PIDFF-AW6","desc":"Fish rejoinCTThresh=0.4 — rejoin path sooner after obstacle bypass (default 0.6)",
     "changes":{1:[("rejoinCTThresh",0.4)]}},

    # ── GROUP AX: vSoft + vMin per-track wider sweep ──────────────────────────────────
    {"id":"PIDFF-AX1","desc":"SC vSoft=0.65 — lower soft speed limit on SC (from 0.80)",
     "changes":{0:[("vSoft",0.65)]}},
    {"id":"PIDFF-AX2","desc":"SC vSoft=0.60 — even lower soft speed limit on SC",
     "changes":{0:[("vSoft",0.60)]}},
    {"id":"PIDFF-AX3","desc":"SC vSoft=0.90 — higher soft speed limit on SC",
     "changes":{0:[("vSoft",0.90)]}},
    {"id":"PIDFF-AX4","desc":"GP vSoft=0.70 — lower soft speed limit on GP (from 0.80 default)",
     "changes":{2:[("vSoft",0.70)]}},
    {"id":"PIDFF-AX5","desc":"GP vSoft=0.65 — even lower soft speed limit on GP",
     "changes":{2:[("vSoft",0.65)]}},
    {"id":"PIDFF-AX6","desc":"Fish vMin=0.30 — lower minimum speed for Fish bowtie (default 0.35)",
     "changes":{1:[("vMin",0.30)]}},
    {"id":"PIDFF-AX7","desc":"SC vMin=0.25 — even lower min speed on SC tight curves",
     "changes":{0:[("vMin",0.25)]}},
    {"id":"PIDFF-AX8","desc":"SC turnRef=0.9 — tighter turn threshold on SC (default 1.1; lowers kTurnSlow activation)",
     "changes":{0:[("turnRef",0.9)]}},

    # ── GROUP AY: 2-param combos SC — most promising SC isolated winners ──────────────
    {"id":"PIDFF-AY1","desc":"SC kCT=0.55+kH=1.65 — SC cross-track + higher heading (both promising)",
     "changes":{0:[("kCT",0.55),("kH",1.65)]}},
    {"id":"PIDFF-AY2","desc":"SC kCT=0.55+kPH=0.20 — SC cross-track + projected heading",
     "changes":{0:[("kCT",0.55),("kPH",0.20)]}},
    {"id":"PIDFF-AY3","desc":"SC kCT=0.55+betaPos=0.15 — SC cross-track + more responsive position",
     "changes":{0:[("kCT",0.55),("betaPos",0.15)]}},
    {"id":"PIDFF-AY4","desc":"SC kCT=0.55+kTurnSlow=0.50 — SC cross-track + slower turns",
     "changes":{0:[("kCT",0.55),("kTurnSlow",0.50)]}},
    {"id":"PIDFF-AY5","desc":"SC kH=1.65+betaPos=0.15 — SC higher heading + responsive position",
     "changes":{0:[("kH",1.65),("betaPos",0.15)]}},
    {"id":"PIDFF-AY6","desc":"SC betaPos=0.15+kIH=0.02 — SC responsive position + integral heading",
     "changes":{0:[("betaPos",0.15),("kIH",0.02)]}},
    {"id":"PIDFF-AY7","desc":"SC kH=1.65+kCT=0.55+kTurnSlow=0.50 — SC triple heading/CT/speed",
     "changes":{0:[("kH",1.65),("kCT",0.55),("kTurnSlow",0.50)]}},
    {"id":"PIDFF-AY8","desc":"SC kPH=0.20+kH=1.65 — SC both heading gains pushed higher",
     "changes":{0:[("kPH",0.20),("kH",1.65)]}},

    # ── GROUP AZ: 2-param combos GP — GP most unexplored ─────────────────────────────
    {"id":"PIDFF-AZ1","desc":"GP kCT=0.55+kTurnSlow=0.45 — GP cross-track + slower at turns",
     "changes":{2:[("kCT",0.55),("kTurnSlow",0.45)]}},
    {"id":"PIDFF-AZ2","desc":"GP kCT=0.55+betaPos=0.15 — GP cross-track + responsive position",
     "changes":{2:[("kCT",0.55),("betaPos",0.15)]}},
    {"id":"PIDFF-AZ3","desc":"GP kCT=0.55+kPH=0.08 — GP cross-track + projected heading",
     "changes":{2:[("kCT",0.55),("kPH",0.08)]}},
    {"id":"PIDFF-AZ4","desc":"GP kTurnSlow=0.45+vMin=0.30 — GP slower turns + lower min speed",
     "changes":{2:[("kTurnSlow",0.45),("vMin",0.30)]}},
    {"id":"PIDFF-AZ5","desc":"GP kTurnSlow=0.45+betaPos=0.15 — GP slower turns + responsive position",
     "changes":{2:[("kTurnSlow",0.45),("betaPos",0.15)]}},
    {"id":"PIDFF-AZ6","desc":"GP kH=1.40+kCT=0.55 — GP lower heading + cross-track",
     "changes":{2:[("kH",1.40),("kCT",0.55)]}},
    {"id":"PIDFF-AZ7","desc":"GP kH=1.40+kTurnSlow=0.45 — GP lower heading + slower turns",
     "changes":{2:[("kH",1.40),("kTurnSlow",0.45)]}},
    {"id":"PIDFF-AZ8","desc":"GP betaPos=0.15+kIH=0.02 — GP responsive position + integral heading",
     "changes":{2:[("betaPos",0.15),("kIH",0.02)]}},

    # ── GROUP BA: 2-param combos Fish ────────────────────────────────────────────────
    {"id":"PIDFF-BA1","desc":"Fish maxSteerStep=0.06+kH=1.20 — Fish smooth steering + lower heading",
     "changes":{1:[("maxSteerStep",0.06),("kH",1.20)]}},
    {"id":"PIDFF-BA2","desc":"Fish maxSteerStep=0.06+kTurnSlow=0.65 — Fish smooth steering + faster approach",
     "changes":{1:[("maxSteerStep",0.06),("kTurnSlow",0.65)]}},
    {"id":"PIDFF-BA3","desc":"Fish kH=1.20+betaPos=0.15 — Fish lower heading + responsive position",
     "changes":{1:[("kH",1.20),("betaPos",0.15)]}},
    {"id":"PIDFF-BA4","desc":"Fish kH=1.20+kIH=0.02 — Fish lower heading + integral",
     "changes":{1:[("kH",1.20),("kIH",0.02)]}},
    {"id":"PIDFF-BA5","desc":"Fish kTurnSlow=0.65+betaPos=0.15 — Fish faster approach + responsive position",
     "changes":{1:[("kTurnSlow",0.65),("betaPos",0.15)]}},
    {"id":"PIDFF-BA6","desc":"Fish betaPos=0.15+maxSteerStep=0.06 — Fish responsive position + smooth steering",
     "changes":{1:[("betaPos",0.15),("maxSteerStep",0.06)]}},

    # ── GROUP BB: kPH combos + kIH combos ────────────────────────────────────────────
    {"id":"PIDFF-BB1","desc":"SC kPH=0.20+kCT=0.55 — SC both passive heading gains",
     "changes":{0:[("kPH",0.20),("kCT",0.55)]}},
    {"id":"PIDFF-BB2","desc":"GP kPH=0.08+kCT=0.55 — GP both passive heading gains",
     "changes":{2:[("kPH",0.08),("kCT",0.55)]}},
    {"id":"PIDFF-BB3","desc":"GP kPH=0.08+kTurnSlow=0.45 — GP projected heading + slower turns",
     "changes":{2:[("kPH",0.08),("kTurnSlow",0.45)]}},
    {"id":"PIDFF-BB4","desc":"SC kIH=0.02+kCT=0.55 — SC integral + cross-track tighter",
     "changes":{0:[("kIH",0.02),("kCT",0.55)]}},
    {"id":"PIDFF-BB5","desc":"GP kIH=0.02+kCT=0.55 — GP integral + cross-track (two untested params)",
     "changes":{2:[("kIH",0.02),("kCT",0.55)]}},
    {"id":"PIDFF-BB6","desc":"GP kIH=0.02+kTurnSlow=0.45 — GP integral + slow turns",
     "changes":{2:[("kIH",0.02),("kTurnSlow",0.45)]}},

    # ── GROUP BC: throttleAlpha combos ───────────────────────────────────────────────
    {"id":"PIDFF-BC1","desc":"SC throttleAlpha=0.70+betaPos=0.15 — SC less speed smooth + responsive position",
     "changes":{0:[("throttleAlpha",0.70),("betaPos",0.15)]}},
    {"id":"PIDFF-BC2","desc":"GP throttleAlpha=0.65+betaPos=0.15 — GP higher throttle smooth + responsive position",
     "changes":{2:[("throttleAlpha",0.65),("betaPos",0.15)]}},
    {"id":"PIDFF-BC3","desc":"GP throttleAlpha=0.65+kCT=0.55 — GP throttle smooth + cross-track",
     "changes":{2:[("throttleAlpha",0.65),("kCT",0.55)]}},
    {"id":"PIDFF-BC4","desc":"Fish throttleAlpha=0.75+maxSteerStep=0.06 — Fish more speed smooth + smooth steering",
     "changes":{1:[("throttleAlpha",0.75),("maxSteerStep",0.06)]}},

    # ── GROUP BD: lookaheadScale combos ──────────────────────────────────────────────
    {"id":"PIDFF-BD1","desc":"SC lookaheadScale=0.75+kH=1.65 — SC shorter lookahead + higher heading",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.75),("kH",1.65)]}},
    {"id":"PIDFF-BD2","desc":"SC lookaheadScale=0.75+kCT=0.55 — SC shorter lookahead + cross-track",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.75),("kCT",0.55)]}},
    {"id":"PIDFF-BD3","desc":"GP lookaheadScale=0.90+kCT=0.55 — GP shorter lookahead + cross-track",
     "changes":{2:[("fixedInputCalib.lookaheadScale",0.90),("kCT",0.55)]}},
    {"id":"PIDFF-BD4","desc":"GP lookaheadScale=0.90+kTurnSlow=0.45 — GP shorter lookahead + slower turns",
     "changes":{2:[("fixedInputCalib.lookaheadScale",0.90),("kTurnSlow",0.45)]}},

    # ── GROUP BE: kCT wide range + steeringScale combos ──────────────────────────────
    {"id":"PIDFF-BE1","desc":"SC kCT=0.70 — higher cross-track on SC (above default 0.60)",
     "changes":{0:[("kCT",0.70)]}},
    {"id":"PIDFF-BE2","desc":"SC kCT=0.45 — very low cross-track on SC",
     "changes":{0:[("kCT",0.45)]}},
    {"id":"PIDFF-BE3","desc":"GP kCT=0.70 — higher cross-track on GP",
     "changes":{2:[("kCT",0.70)]}},
    {"id":"PIDFF-BE4","desc":"SC steeringScale=0.58+kCT=0.55 — SC reduce steering input + cross-track",
     "changes":{0:[("fixedInputCalib.steeringScale",0.58),("kCT",0.55)]}},
    {"id":"PIDFF-BE5","desc":"GP steeringScale=0.48+kCT=0.55 — GP reduce steering input + cross-track",
     "changes":{2:[("fixedInputCalib.steeringScale",0.48),("kCT",0.55)]}},

    # ── GROUP BF: 3-param combos per-track ───────────────────────────────────────────
    {"id":"PIDFF-BF1","desc":"SC kCT=0.55+kH=1.65+betaPos=0.15 — SC triple (cross-track, heading, position)",
     "changes":{0:[("kCT",0.55),("kH",1.65),("betaPos",0.15)]}},
    {"id":"PIDFF-BF2","desc":"SC kCT=0.55+kH=1.65+kIH=0.02 — SC triple (cross-track, heading, integral)",
     "changes":{0:[("kCT",0.55),("kH",1.65),("kIH",0.02)]}},
    {"id":"PIDFF-BF3","desc":"GP kCT=0.55+kTurnSlow=0.45+betaPos=0.15 — GP triple (CT, slow turns, position)",
     "changes":{2:[("kCT",0.55),("kTurnSlow",0.45),("betaPos",0.15)]}},
    {"id":"PIDFF-BF4","desc":"GP kCT=0.55+kTurnSlow=0.45+kIH=0.02 — GP triple (CT, slow turns, integral)",
     "changes":{2:[("kCT",0.55),("kTurnSlow",0.45),("kIH",0.02)]}},
    {"id":"PIDFF-BF5","desc":"Fish maxSteerStep=0.06+kH=1.20+betaPos=0.15 — Fish triple",
     "changes":{1:[("maxSteerStep",0.06),("kH",1.20),("betaPos",0.15)]}},
    {"id":"PIDFF-BF6","desc":"GP kPH=0.08+kCT=0.55+kTurnSlow=0.45 — GP passive control triple",
     "changes":{2:[("kPH",0.08),("kCT",0.55),("kTurnSlow",0.45)]}},

    # ── GROUP BG: Multi-track combos — apply winning params across tracks ─────────────
    {"id":"PIDFF-BG1","desc":"All-track betaPos=0.15 — more responsive position tracking on ALL 3 tracks",
     "changes":{0:[("betaPos",0.15)], 1:[("betaPos",0.15)], 2:[("betaPos",0.15)]}},
    {"id":"PIDFF-BG2","desc":"All-track kIH=0.02+betaPos=0.15 — integral + position on all tracks",
     "changes":{0:[("kIH",0.02),("betaPos",0.15)], 1:[("kIH",0.02),("betaPos",0.15)], 2:[("kIH",0.02),("betaPos",0.15)]}},
    {"id":"PIDFF-BG3","desc":"SC kCT=0.55+GP kCT=0.55 — reduce cross-track on both SC and GP simultaneously",
     "changes":{0:[("kCT",0.55)], 2:[("kCT",0.55)]}},
    {"id":"PIDFF-BG4","desc":"SC kCT=0.55+GP kCT=0.55+GP kTurnSlow=0.45 — SC+GP control combo",
     "changes":{0:[("kCT",0.55)], 2:[("kCT",0.55),("kTurnSlow",0.45)]}},
    {"id":"PIDFF-BG5","desc":"SC kH=1.65+Fish kH=1.20+GP kH=1.40 — all heading gains nudged to new range",
     "changes":{0:[("kH",1.65)], 1:[("kH",1.20)], 2:[("kH",1.40)]}},
    {"id":"PIDFF-BG6","desc":"All-track betaSpeed=0.08 — faster speed response on all tracks",
     "changes":{0:[("betaSpeed",0.08)], 1:[("betaSpeed",0.08)], 2:[("betaSpeed",0.08)]}},

    # ── GROUP BH: SC acc=889 peak capture ─────────────────────────────────────────────
    # BD1 hit SC acc=889 (kH=1.65+lookaheadScale=0.75) but smooth dropped → REJECT
    # Now baseline has kPH=0.10+kIH=0.02 → kH=1.65 may behave differently. Capture it.
    {"id":"PIDFF-BH1","desc":"SC kH=1.62 — fine between 1.60(current) and 1.65(BD1 peak); new baseline kPH=0.10",
     "changes":{0:[("kH",1.62)]}},
    {"id":"PIDFF-BH2","desc":"SC kH=1.65 — isolated with new baseline (kPH=0.10+kIH=0.02 active); AI6 was old baseline",
     "changes":{0:[("kH",1.65)]}},
    {"id":"PIDFF-BH3","desc":"SC kH=1.63 — very fine-grain toward BD1 peak",
     "changes":{0:[("kH",1.63)]}},
    {"id":"PIDFF-BH4","desc":"SC lookaheadScale=0.77 — gentle reduction (BD1 used 0.75, smooth dropped; try softer)",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.77)]}},
    {"id":"PIDFF-BH5","desc":"SC lookaheadScale=0.75+kH=1.62 — BD1 variant with softer kH (BD1=1.65 lost smooth)",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.75),("kH",1.62)]}},
    {"id":"PIDFF-BH6","desc":"SC kH=1.65+kIH=0.01 — peak kH with slightly lighter integral (half of current 0.02)",
     "changes":{0:[("kH",1.65),("kIH",0.01)]}},
    {"id":"PIDFF-BH7","desc":"SC kCT=0.55 — re-test with kPH=0.10 active (AG1 delta=0 but ran with kPH=0.15)",
     "changes":{0:[("kCT",0.55)]}},
    {"id":"PIDFF-BH8","desc":"SC kH=1.62+kPH=0.08 — push kPH further down with higher kH",
     "changes":{0:[("kH",1.62),("kPH",0.08)]}},
    {"id":"PIDFF-BH9","desc":"SC kH=1.65+kCT=0.55 — high heading + cross-track with new kPH=0.10 baseline",
     "changes":{0:[("kH",1.65),("kCT",0.55)]}},
    {"id":"PIDFF-BH10","desc":"SC lookaheadScale=0.75+kH=1.60 — BD1 lookahead but original kH (isolate lookahead effect)",
     "changes":{0:[("fixedInputCalib.lookaheadScale",0.75),("kH",1.60)]}},

    # ── GROUP BI: Fish acc=871 capture ────────────────────────────────────────────────
    # AT4 (Fish kH=1.30) hit Fish acc=871 but smooth dropped 377→376 → REJECT by 1pt
    # Need kH=1.30 without smooth penalty, or acc=871 via different param
    {"id":"PIDFF-BI1","desc":"Fish kH=1.27 — tiny step up from 1.25; less smooth penalty than 1.30",
     "changes":{1:[("kH",1.27)]}},
    {"id":"PIDFF-BI2","desc":"Fish kH=1.28 — fine-grain; balance between 1.25 and 1.30",
     "changes":{1:[("kH",1.28)]}},
    {"id":"PIDFF-BI3","desc":"Fish kH=1.30+betaHeading=0.30 — kH push + less heading smoothing (may restore smooth)",
     "changes":{1:[("kH",1.30),("betaHeading",0.30)]}},
    {"id":"PIDFF-BI4","desc":"Fish kH=1.30+maxSteerStep=0.05 — kH push + smooth steering to preserve smooth score",
     "changes":{1:[("kH",1.30),("maxSteerStep",0.05)]}},
    {"id":"PIDFF-BI5","desc":"Fish kH=1.30+kPH=0.05 — kH push + slightly more projected heading",
     "changes":{1:[("kH",1.30),("kPH",0.05)]}},
    {"id":"PIDFF-BI6","desc":"Fish lookaheadScale=1.07 — fine between 1.05(KEEP) and 1.10(AR5 delta=-1)",
     "changes":{1:[("fixedInputCalib.lookaheadScale",1.07)]}},
    {"id":"PIDFF-BI7","desc":"Fish betaHeading=0.30 — isolated heading smoothing reduction (may improve acc+smooth)",
     "changes":{1:[("betaHeading",0.30)]}},
    {"id":"PIDFF-BI8","desc":"Fish kTurnSlow=0.62 — slightly faster at bowtie approach (from 0.60)",
     "changes":{1:[("kTurnSlow",0.62)]}},

    # ── GROUP BJ: GP targeted with kTurnSlow=0.45 now in baseline ─────────────────────
    # AG experiments ran BEFORE AH1 KEEP → kTurnSlow was 0.50. Re-test key GP params.
    {"id":"PIDFF-BJ1","desc":"GP kCT=0.55 — re-test; AG4 ran with old kTurnSlow=0.50, now 0.45 in baseline",
     "changes":{2:[("kCT",0.55)]}},
    {"id":"PIDFF-BJ2","desc":"GP kH=1.42 — fine-grain between 1.40(delta=-2) and 1.45(current)",
     "changes":{2:[("kH",1.42)]}},
    {"id":"PIDFF-BJ3","desc":"GP kPH=0.06 — fine between 0.05(current) and 0.08(tested delta=-2)",
     "changes":{2:[("kPH",0.06)]}},
    {"id":"PIDFF-BJ4","desc":"GP kTurnSlow=0.42 — fine between 0.40(AH2 delta=-1) and 0.45(KEEP)",
     "changes":{2:[("kTurnSlow",0.42)]}},
    {"id":"PIDFF-BJ5","desc":"GP lookaheadScale=0.92 — fine between 0.90(delta=-2) and 0.95(current)",
     "changes":{2:[("fixedInputCalib.lookaheadScale",0.92)]}},
    {"id":"PIDFF-BJ6","desc":"GP kIH=0.02 — re-test; AD4 delta=0 with old kTurnSlow=0.50, now 0.45",
     "changes":{2:[("kIH",0.02)]}},
    {"id":"PIDFF-BJ7","desc":"GP steeringScale=0.51 — fine between 0.50(current) and 0.52(AS7 delta=0)",
     "changes":{2:[("fixedInputCalib.steeringScale",0.51)]}},

    # ── GROUP BK: Smart combos using new KEEPs as baseline ────────────────────────────
    {"id":"PIDFF-BK1","desc":"SC kH=1.62+kCT=0.55 — fine kH + cross-track with new kPH=0.10 baseline",
     "changes":{0:[("kH",1.62),("kCT",0.55)]}},
    {"id":"PIDFF-BK2","desc":"SC kH=1.62+betaPos=0.15 — fine kH + responsive position",
     "changes":{0:[("kH",1.62),("betaPos",0.15)]}},
    {"id":"PIDFF-BK3","desc":"Fish kH=1.30+kTurnSlow=0.62 — peak heading + faster approach to bowtie",
     "changes":{1:[("kH",1.30),("kTurnSlow",0.62)]}},
    {"id":"PIDFF-BK4","desc":"GP kCT=0.55+kPH=0.06 — GP cross-track + projected heading fine-grain",
     "changes":{2:[("kCT",0.55),("kPH",0.06)]}},
    {"id":"PIDFF-BK5","desc":"GP kTurnSlow=0.42+kCT=0.55 — GP fine turn speed + cross-track",
     "changes":{2:[("kTurnSlow",0.42),("kCT",0.55)]}},
    {"id":"PIDFF-BK6","desc":"SC kH=1.62+kIH=0.03 — fine kH + stronger integral (kIH=0.02 currently in)",
     "changes":{0:[("kH",1.62),("kIH",0.03)]}},
    {"id":"PIDFF-BK7","desc":"Fish kH=1.28+betaHeading=0.30 — fine kH + less heading smoothing",
     "changes":{1:[("kH",1.28),("betaHeading",0.30)]}},
    {"id":"PIDFF-BK8","desc":"SC kPH=0.08+kCT=0.55 — push kPH further + cross-track",
     "changes":{0:[("kPH",0.08),("kCT",0.55)]}},
    {"id":"PIDFF-BK9","desc":"GP kH=1.42+kCT=0.55 — GP fine heading + cross-track",
     "changes":{2:[("kH",1.42),("kCT",0.55)]}},
    {"id":"PIDFF-BK10","desc":"SC kH=1.65+kIH=0.02+kPH=0.08 — SC triple fine-tune: heading peak + integral + less projection",
     "changes":{0:[("kH",1.65),("kIH",0.02),("kPH",0.08)]}},

    # ── GROUP BL: Fish re-test with new baseline (kH=1.30+betaH=0.30+kPH=0.05) ──────
    # Many Fish params were tested with OLD baseline (kH=1.25, betaH=0.35, kPH=0.06).
    # Now that BI3+BI5 changed all three, re-test promising params with the new baseline.
    {"id":"PIDFF-BL1","desc":"Fish kCT=0.52 — re-test cross-track with new kH=1.30+betaH=0.30+kPH=0.05 baseline",
     "changes":{1:[("kCT",0.52)]}},
    {"id":"PIDFF-BL2","desc":"Fish kCT=0.48 — slightly less cross-track with new baseline",
     "changes":{1:[("kCT",0.48)]}},
    {"id":"PIDFF-BL3","desc":"Fish steeringScale=0.58 — up from 0.57 (old tests ran with kH=1.25)",
     "changes":{1:[("steeringScale",0.58)]}},
    {"id":"PIDFF-BL4","desc":"Fish steeringScale=0.56 — down from 0.57 with new aggressive kH=1.30",
     "changes":{1:[("steeringScale",0.56)]}},
    {"id":"PIDFF-BL5","desc":"Fish lookaheadScale=1.03 — gentle reduction from 1.05 with new baseline",
     "changes":{1:[("fixedInputCalib.lookaheadScale",1.03)]}},
    {"id":"PIDFF-BL6","desc":"Fish lookaheadScale=1.08 — increase from 1.05 with new baseline",
     "changes":{1:[("fixedInputCalib.lookaheadScale",1.08)]}},
    {"id":"PIDFF-BL7","desc":"Fish bypassMinScale=0.60 — less bypass with new heading params",
     "changes":{1:[("bypassMinScale",0.60)]}},
    {"id":"PIDFF-BL8","desc":"Fish bypassMinScale=0.70 — more bypass with new heading params",
     "changes":{1:[("bypassMinScale",0.70)]}},
    {"id":"PIDFF-BL9","desc":"Fish throttleAlpha=0.65 — less throttle smoothing (more responsive throttle)",
     "changes":{1:[("throttleAlpha",0.65)]}},
    {"id":"PIDFF-BL10","desc":"Fish throttleAlpha=0.75 — more throttle smoothing (less oscillation)",
     "changes":{1:[("throttleAlpha",0.75)]}},
    {"id":"PIDFF-BL11","desc":"Fish kH=1.32 — slightly higher heading with new betaH=0.30+kPH=0.05 baseline",
     "changes":{1:[("kH",1.32)]}},
    {"id":"PIDFF-BL12","desc":"Fish kH=1.28 — fine-grain with new betaH=0.30+kPH=0.05 (BI2 ran with OLD betaH=0.35)",
     "changes":{1:[("kH",1.28)]}},
    {"id":"PIDFF-BL13","desc":"Fish kPH=0.04 — push projected heading even lower (was 0.06→0.05 helped smooth)",
     "changes":{1:[("kPH",0.04)]}},
    {"id":"PIDFF-BL14","desc":"Fish kPH=0.03 — very aggressive reduction of projected heading",
     "changes":{1:[("kPH",0.03)]}},
    {"id":"PIDFF-BL15","desc":"Fish betaHeading=0.28 — even less heading smoothing than BI3 KEEP (0.30)",
     "changes":{1:[("betaHeading",0.28)]}},
    {"id":"PIDFF-BL16","desc":"Fish kTurnSlow=0.58 — slightly slower bowtie approach with new baseline",
     "changes":{1:[("kTurnSlow",0.58)]}},
    {"id":"PIDFF-BL17","desc":"Fish kIH=0.02 — add integral to Fish (helped SC; new baseline may respond differently)",
     "changes":{1:[("kIH",0.02)]}},
    {"id":"PIDFF-BL18","desc":"Fish kH=1.30+kCT=0.52 — heading peak + slightly more cross-track",
     "changes":{1:[("kH",1.30),("kCT",0.52)]}},
    {"id":"PIDFF-BL19","desc":"Fish kH=1.32+betaHeading=0.28 — push both heading gain and smoothing",
     "changes":{1:[("kH",1.32),("betaHeading",0.28)]}},
    {"id":"PIDFF-BL20","desc":"Fish kPH=0.04+steeringScale=0.58 — less projection + wider steering",
     "changes":{1:[("kPH",0.04),("steeringScale",0.58)]}},

    # ── GROUP BM: SC unexplored params ────────────────────────────────────────────────
    # SC acc=888 smooth=374 seems stuck; try throttle/velocity params never explored
    {"id":"PIDFF-BM1","desc":"SC throttleAlpha=0.70 — less throttle smoothing (more responsive, may gain acc)",
     "changes":{0:[("throttleAlpha",0.70)]}},
    {"id":"PIDFF-BM2","desc":"SC throttleAlpha=0.80 — more throttle smoothing (less oscillation, may gain smooth)",
     "changes":{0:[("throttleAlpha",0.80)]}},
    {"id":"PIDFF-BM3","desc":"SC kV=0.95 — slightly less velocity tracking (loosen speed constraint)",
     "changes":{0:[("kV",0.95)]}},
    {"id":"PIDFF-BM4","desc":"SC kV=1.05 — slightly more velocity tracking",
     "changes":{0:[("kV",1.05)]}},
    {"id":"PIDFF-BM5","desc":"SC maxSteerStep=0.06 — slightly more steer freedom (X3 KEEP was 0.05)",
     "changes":{0:[("maxSteerStep",0.06)]}},
    {"id":"PIDFF-BM6","desc":"SC maxSteerStep=0.04 — slightly tighter steer (smoother but slower correction)",
     "changes":{0:[("maxSteerStep",0.04)]}},
    {"id":"PIDFF-BM7","desc":"SC kIH=0.01 — lighter integral than AD1 KEEP (0.02); test if less is more",
     "changes":{0:[("kIH",0.01)]}},
    {"id":"PIDFF-BM8","desc":"SC kIH=0.03 — stronger integral than AD1 KEEP; BH9 ran with kIH=0.03 but also kH=1.65",
     "changes":{0:[("kIH",0.03)]}},
    {"id":"PIDFF-BM9","desc":"SC alphaOffset=-0.08 — less steering calibration offset (was -0.10)",
     "changes":{0:[("fixedInputCalib.alphaOffset",-0.08)]}},
    {"id":"PIDFF-BM10","desc":"SC alphaOffset=-0.12 — more steering calibration offset",
     "changes":{0:[("fixedInputCalib.alphaOffset",-0.12)]}},

    # ── GROUP BN: GP fresh ideas ────────────────────────────────────────────────────
    {"id":"PIDFF-BN1","desc":"GP betaHeading=0.25 — less heading smoothing (more heading responsiveness)",
     "changes":{2:[("betaHeading",0.25)]}},
    {"id":"PIDFF-BN2","desc":"GP betaHeading=0.35 — more heading smoothing (AA4 KEEP was 0.30→KEEP vs 0.25)",
     "changes":{2:[("betaHeading",0.35)]}},
    {"id":"PIDFF-BN3","desc":"GP kH=1.47 — fine between 1.45(current) and 1.50(delta=-1 region)",
     "changes":{2:[("kH",1.47)]}},
    {"id":"PIDFF-BN4","desc":"GP kH=1.43 — fine below current, near sweet spot",
     "changes":{2:[("kH",1.43)]}},
    {"id":"PIDFF-BN5","desc":"GP Ndetect=3 — look further ahead on GP (more preview points)",
     "changes":{2:[("Ndetect",3)]}},
    {"id":"PIDFF-BN6","desc":"GP throttleAlpha=0.75 — more throttle smoothing on GP (may gain smooth)",
     "changes":{2:[("throttleAlpha",0.75)]}},
    {"id":"PIDFF-BN7","desc":"GP throttleAlpha=0.65 — less throttle smoothing (more responsive throttle)",
     "changes":{2:[("throttleAlpha",0.65)]}},
    {"id":"PIDFF-BN8","desc":"GP alphaOffset=-0.08 — less steering bias offset (was -0.10)",
     "changes":{2:[("fixedInputCalib.alphaOffset",-0.08)]}},
    {"id":"PIDFF-BN9","desc":"GP vMaxCap=5.0 — reduce max speed cap on GP (more control at corners)",
     "changes":{2:[("fixedInputCalib.vMaxCap",5.0)]}},
    {"id":"PIDFF-BN10","desc":"GP vMaxCap=6.0 — increase max speed cap on GP (more throughput)",
     "changes":{2:[("fixedInputCalib.vMaxCap",6.0)]}},

]

# ── Main loop ─────────────────────────────────────────────────────────────────────

def main():
    global ROLLING_BEST, CURRENT_SCORES, CFG_STATE

    experiments = SMOKE_EXPERIMENTS if SMOKE_ONLY else FULL_EXPERIMENTS
    total       = len(experiments)
    start_best  = ROLLING_BEST
    mode_label  = "SMOKE (5 experiments)" if SMOKE_ONLY else f"FULL ({total} experiments)"

    if SMOKE_ONLY:
        print("⚠️  SMOKE_ONLY=True — running 5 smoke experiments. Set SMOKE_ONLY=False for full batch.")

    print(f"\nOttopia PID+FF Runner — {mode_label}")
    print(f"Baseline: rollingBest={ROLLING_BEST} (Overnight 2.0, 2026-04-08)")
    print(f"  S-Curve:    acc={CURRENT_SCORES['S-Curve']['acc']} sm={CURRENT_SCORES['S-Curve']['smooth']}")
    print(f"  Figure-ish: acc={CURRENT_SCORES['Figure-ish']['acc']} sm={CURRENT_SCORES['Figure-ish']['smooth']}")
    print(f"  Grand Prix: acc={CURRENT_SCORES['Grand Prix']['acc']} sm={CURRENT_SCORES['Grand Prix']['smooth']}")
    print(f"Controller: {CONTROLLER.name}")
    print(f"No early-stop — running ALL {total} experiments\n")

    if not RESULTS_MD.exists():
        with open(RESULTS_MD, "w", encoding="utf-8") as f:
            f.write("# PID+FF Experiment Results\n")
            f.write(f"> Started: {datetime.now().isoformat()}\n")
            f.write(f"> Mode: {mode_label}\n")
            f.write(f"> rollingBest at start: {ROLLING_BEST}\n")
            f.write(f"> Experiments: {total}\n\n")
            f.write("| # | Change | S-acc | S-sm | F-acc | F-sm | GP-acc | GP-sm | Total | Δ | Decision | Insight |\n")
            f.write("|---|--------|-------|------|-------|------|--------|-------|-------|---|----------|--------|\n")

    base_code = CONTROLLER.read_text(encoding="utf-8")
    consec_rejects = 0
    kept_count = 0
    kept_ids = []

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=False)
        page = browser.new_page()
        page.set_viewport_size({"width": 1600, "height": 900})
        page.goto(SIMULATOR_URL)
        page.wait_for_load_state("networkidle")
        time.sleep(2)

        resuming = bool(RESUME_FROM)

        for i, exp in enumerate(experiments, 1):
            exp_id     = exp["id"]
            desc       = exp["desc"]
            per_track  = exp["changes"]  # {track_id: [(key, val), ...]}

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
            # PIDFF: reject a track if it has collision OR progress < 700/bonus < 400.
            # Each track in per_track gets its own verdict independently.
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

                if t_res.get("prog", 0) < 700 or t_res.get("bonus", 0) < 400:
                    rejected_notes.append(f"{tname}:PROGRESS")
                    print(f"    ❌ {tname}: progress check failed prog={t_res.get('prog',0)} bonus={t_res.get('bonus',0)}")
                    continue

                if t_new_acc + t_res["smooth"] > t_old_acc + CURRENT_SCORES[tname]["smooth"]:
                    CFG_STATE[tid] = new_cfg[tid]
                    CURRENT_SCORES[tname] = {"acc": t_new_acc, "smooth": t_res["smooth"]}
                    kept_tracks.append(tname)
                    delta_a = t_new_acc - t_old_acc
                    delta_s = t_res["smooth"] - CURRENT_SCORES[tname]["smooth"]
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
                new_code = _patch_controller(base_code, CFG_STATE)
                CONTROLLER.write_text(new_code, encoding="utf-8")
                base_code = CONTROLLER.read_text(encoding="utf-8")
                kept_ids.append(exp_id)
                _git_commit(
                    f"[PIDFF] {exp_id}: {desc[:50]} | kept={kept_tracks} | total={ROLLING_BEST}"
                )
            else:
                decision = f"❌ REJECT ALL ({', '.join(rejected_notes)})"
                CONTROLLER.write_text(_patch_controller(base_code, CFG_STATE), encoding="utf-8")
                consec_rejects += 1

            insight = _make_insight(results, delta, decision)
            _log(exp_id, desc, results, total_score, delta, decision, insight)
            print(f"  → {decision}  total={total_score}  Δ{delta:+d}  rollingBest={ROLLING_BEST}")
            print(f"     SC acc={results['S-Curve']['acc']}  Fish acc={results['Figure-ish']['acc']}  GP acc={results['Grand Prix']['acc']}")

        browser.close()

    # ── End-of-run summary ────────────────────────────────────────────────────
    summary = (
        f"\n> **Session ended:** {datetime.now().isoformat()}\n"
        f"> **Mode:** {mode_label}\n"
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

    # ── Smoke pass/fail recommendation ────────────────────────────────────────
    if SMOKE_ONLY:
        if kept_count > 0:
            print(f"\n✅ Smoke passed — architecture shows improvement (KEEPs: {', '.join(kept_ids)}).")
            print("   Update FULL_EXPERIMENTS combos with winners, then set SMOKE_ONLY=False.")
        else:
            print("\n⚠️  No smoke improvements — review params before full run.")


if __name__ == "__main__":
    main()
