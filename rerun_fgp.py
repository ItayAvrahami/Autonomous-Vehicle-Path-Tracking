"""
Re-run F-ish and GP experiments from followup_run — with CORRECT CFG.

Background: followup_run.py ran all 75 experiments but loaded the overnight CFG_STATE
from the Python module, which only had H44's betaSpeed=0.15 for F-ish (not the other
15 overnight KEEPs). All F-ish and GP experiments were therefore rejected vs wrong base.

This script re-runs only the F-ish (track 1) and GP (track 2) experiments
with the correct final CFG_STATE.

Correct baseline (post-overnight + S-Curve followup KEEPs, manually verified 2026-04-07):
  S-Curve:    878+700+371+400 = 2349  (NOT retested here)
  Figure-ish: 857+700+372+400 = 2329
  Grand Prix: 866+700+376+400 = 2342
  TOTAL = 7020

Usage:
    cd homework/ottopia
    python rerun_fgp.py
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
CONTROLLER    = BASE / "agent_controller_test.js"
RESULTS_MD    = BASE / "rerun_fgp_results.md"
RESULTS_JSON  = BASE / "rerun_fgp_results.json"
SIMULATOR_URL = "https://ottopia-tech.github.io/robot-path-tracker-challenge/"

TRACK_VALS  = {"S-Curve": "0", "Figure-ish": "1", "Grand Prix": "2"}
TRACK_LABEL = {0: "S-Curve", 1: "Figure-ish", 2: "Grand Prix"}

# ── Baseline after Q series complete (2026-04-08, Q3+Q11+Q19 KEEPs) ───────────
# S-Curve:    878+700+371+400 = 2349  (unchanged)
# Figure-ish: 869+700+377+400 = 2346  ← Overnight 2.0 KEEPs: kH→1.25, kTurnSlow→0.60, kCT→0.50, betaSpeed→0.10, kPH→0.06
# Grand Prix: 869+700+376+400 = 2345  ← Overnight 2.0 KEEPs: kPH→0.05, steeringScale→0.50, vMaxCap→5.5
# TOTAL = 7040  (+20 vs 7020 baseline, all collision-clean)
ROLLING_BEST = 7040

CURRENT_SCORES = {
    "S-Curve":    {"acc": 878, "smooth": 371},
    "Figure-ish": {"acc": 869, "smooth": 377},  # Overnight 2.0 final
    "Grand Prix":  {"acc": 869, "smooth": 376},  # Overnight 2.0 final
}

# ── Resume control ─────────────────────────────────────────────────────────────
RESUME_FROM = "FW-A1"   # FW batch — forwardWindow/backWindow exploration (7040 baseline)

# ── Final CFG_STATE — Overnight 2.0 (collision-clean) ─────────────────────────
# 12 KEEPs: A1(+3) A2(+1) A3(+2) B1(+1) D1(+1) D4(+1) G5(+2) P3(+2) Q11(+1) Q19(+3) S2(+1) S4(+2)
CFG_STATE = {
    0: {  # S-Curve — unchanged
        "fixedInputCalib": {"alphaOffset": -0.10, "vMaxCap": 5.0},
        "kV": 1.00,
        "maxSteerStep": 0.06,
        "kH": 1.60,
        "kPH": 0.15,
        "kTurnSlow": 0.55,
        "throttleAlpha": 0.75,
        "betaHeading": 0.25,
    },
    1: {  # Figure-ish — 7040 final
        "fixedInputCalib": {"vMaxCap": 6.0},
        "vSoft": 0.65,
        "endApproachDist": 4.0,
        "endStopDist": 1.5,
        "endArmTicks": 2,
        "betaSpeed": 0.10,   # P3: 0.15→0.10
        "kH": 1.25,          # A3: 1.55→1.45→1.35→1.25
        "kPH": 0.06,         # S4: 0.15→0.12→0.09→0.06
        "steeringScale": 0.57,
        "kTurnSlow": 0.60,   # B1: 0.55→0.60
        "Ndetect": 2,
        "bypassMinScale": 0.65,
        "detourPathBlend": 0.15,
        "kCT": 0.50,         # G5: 0.60→0.50
    },
    2: {  # Grand Prix — 7040 final
        "kH": 1.45,
        "kPH": 0.05,         # D1: 0.10→0.05
        "betaHeading": 0.25,
        "Ndetect": 2,
        "fixedInputCalib": {"steeringScale": 0.50, "alphaOffset": -0.10, "lookaheadScale": 0.95, "vMaxCap": 5.5},  # D4+Q11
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
        "// trackId: 0=S-Curve, 1=Figure-ish, 2=Grand Prix, -1/unknown \u2192 fallback to CFG_UNIVERSAL_BEST",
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
        if page.evaluate("() => document.getElementById('startRunBtn').textContent.includes('\u25ba')"):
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
            print("\u26a0\ufe0f  retry...", end=" ", flush=True)
            time.sleep(3)
            r = _inject_and_run(page, code, val, name)
        if r["collision"]:
            print("\U0001f4a5COLLISION")
        elif r["diverged"]:
            print("\U0001f4a5DIVERGED")
        elif r.get("acc") is None:
            print("\u274c SCORE READ FAILED")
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
    return f"\u0394{delta:+d}. " + ("; ".join(parts) if parts else "no component change")

def _git_commit(msg):
    try:
        subprocess.run(["git","add",str(CONTROLLER)], cwd=BASE, check=True, capture_output=True)
        subprocess.run(["git","commit","-m",msg,
                        "--trailer","Co-authored-by: Copilot <223556219+Copilot@users.noreply.github.com>"],
                       cwd=BASE, check=True, capture_output=True)
        print(f"  \U0001f4dd git: {msg[:70]}")
    except Exception as e:
        print(f"  \u26a0\ufe0f git failed: {e}")

# ── Experiments — F-ish (track 1) and GP (track 2) only ───────────────────────

EXPERIMENTS = [

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP A: Push F-ish kH further (1.70→1.55 gave +22 overnight)
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-A1","desc":"F-ish kH →1.45 (continue downward trend; 1.70→1.55 gave +22)",
     "track":1,"changes":[("kH",1.45)]},
    {"id":"FU-A2","desc":"F-ish kH →1.35 (aggressive — bowtie forgives heading errors)",
     "track":1,"changes":[("kH",1.35)]},
    {"id":"FU-A3","desc":"F-ish kH →1.25 (very aggressive — test lower bound)",
     "track":1,"changes":[("kH",1.25)]},
    {"id":"FU-A6","desc":"GP kH →1.40 (was -1 before; retry with better baseline)",
     "track":2,"changes":[("kH",1.40)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP B: kTurnSlow push (F-ish 0.55 kept +5 overnight)
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-B1","desc":"F-ish kTurnSlow 0.55→0.60 (earlier slowdown on bowtie)",
     "track":1,"changes":[("kTurnSlow",0.60)]},
    {"id":"FU-B2","desc":"F-ish kTurnSlow →0.65 (push further if B1 kept)",
     "track":1,"changes":[("kTurnSlow",0.65)]},
    {"id":"FU-B3","desc":"GP kTurnSlow 0.50→0.55 (match F-ish winning param on GP)",
     "track":2,"changes":[("kTurnSlow",0.55)]},
    {"id":"FU-B4","desc":"GP kTurnSlow →0.60 (push further if B3 kept)",
     "track":2,"changes":[("kTurnSlow",0.60)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP D: GP push further
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-D1","desc":"GP kPH 0.10→0.05 (push further from kept 0.10)",
     "track":2,"changes":[("kPH",0.05)]},
    {"id":"FU-D2","desc":"GP vSoft 0.80→0.70 (softer CT on GP wide curves)",
     "track":2,"changes":[("vSoft",0.70)]},
    {"id":"FU-D3","desc":"GP kV 0.90→0.95 (match S-Curve kept param on GP long straights)",
     "track":2,"changes":[("kV",0.95)]},
    {"id":"FU-D4","desc":"GP steeringScale 0.52→0.50 (slight further reduction on GP)",
     "track":2,"changes":[("fixedInputCalib.steeringScale",0.50)]},
    {"id":"FU-D5","desc":"GP betaSpeed 0.10→0.15 (match F-ish kept; faster speed on GP)",
     "track":2,"changes":[("betaSpeed",0.15)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP E: lookaheadMin per-track
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-E3","desc":"F-ish lookaheadMin 1.2→1.0 (tighter on bowtie crossings)",
     "track":1,"changes":[("lookaheadMin",1.0)]},
    {"id":"FU-E4","desc":"GP lookaheadMin 1.2→1.5 (further lookahead on GP long straights)",
     "track":2,"changes":[("lookaheadMin",1.5)]},
    {"id":"FU-E5","desc":"GP lookaheadMin 1.2→1.8 (even further on GP)",
     "track":2,"changes":[("lookaheadMin",1.8)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP F: lookaheadMax per-track
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-F3","desc":"GP lookaheadMax 4.5→5.5 (further reach on GP long straights)",
     "track":2,"changes":[("lookaheadMax",5.5)]},
    {"id":"FU-F4","desc":"GP lookaheadMax 4.5→6.0 (very far on GP)",
     "track":2,"changes":[("lookaheadMax",6.0)]},
    {"id":"FU-F5","desc":"F-ish lookaheadMax 4.5→3.5 (tighter on bowtie)",
     "track":1,"changes":[("lookaheadMax",3.5)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP G: kCT per-track
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-G4","desc":"F-ish kCT 0.60→0.70 (more CT correction on bowtie)",
     "track":1,"changes":[("kCT",0.70)]},
    {"id":"FU-G5","desc":"F-ish kCT 0.60→0.50 (less CT on bowtie)",
     "track":1,"changes":[("kCT",0.50)]},
    {"id":"FU-G6","desc":"GP kCT 0.60→0.70 (more CT on GP — wide curves need precision)",
     "track":2,"changes":[("kCT",0.70)]},
    {"id":"FU-G7","desc":"GP kCT 0.60→0.50 (less CT on GP)",
     "track":2,"changes":[("kCT",0.50)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP H: throttleAlpha per-track (speed smoothing → smoothness score!)
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-H3","desc":"F-ish throttleAlpha 0.60→0.70 (smoother speed on bowtie)",
     "track":1,"changes":[("throttleAlpha",0.70)]},
    {"id":"FU-H3b","desc":"F-ish throttleAlpha 0.60→0.75 (solo — matches S-Curve win value before testing combo)",
     "track":1,"changes":[("throttleAlpha",0.75)]},
    {"id":"FU-H4","desc":"F-ish throttleAlpha 0.60→0.80 (very smooth on F-ish)",
     "track":1,"changes":[("throttleAlpha",0.80)]},
    {"id":"FU-H5","desc":"GP throttleAlpha 0.60→0.70 (smoother speed on GP)",
     "track":2,"changes":[("throttleAlpha",0.70)]},
    {"id":"FU-H5b","desc":"GP throttleAlpha 0.60→0.75 (solo — matches S-Curve win value before testing combo)",
     "track":2,"changes":[("throttleAlpha",0.75)]},
    {"id":"FU-H6","desc":"GP throttleAlpha 0.60→0.80 (very smooth on GP long straights)",
     "track":2,"changes":[("throttleAlpha",0.80)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP I: vMaxCap per-track (speed ceiling = 6.0 global)
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-I5","desc":"F-ish vMaxCap 6.0→5.0 (slower ceiling on bowtie — more control)",
     "track":1,"changes":[("fixedInputCalib.vMaxCap",5.0)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP J: kV push further
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-J3","desc":"GP kV 0.90→0.95 (match S-Curve win on GP)",
     "track":2,"changes":[("kV",0.95)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP K: Smoothness — betaHeading and maxSteerStep
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-K6","desc":"GP maxSteerStep 0.07→0.06 (smoother steering on GP — matched S-Curve win FU-K4)",
     "track":2,"changes":[("maxSteerStep",0.06)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP L: vMin per-track
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-L2","desc":"GP vMin 0.35→0.40 (faster minimum on GP — never slows too much)",
     "track":2,"changes":[("vMin",0.40)]},
    {"id":"FU-L3","desc":"F-ish vMin 0.35→0.25 (slower minimum on bowtie crossing)",
     "track":1,"changes":[("vMin",0.25)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP M: Combos
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-M1","desc":"F-ish combo: kH=1.45 + kTurnSlow=0.60 + kPH=0.10",
     "track":1,"changes":[("kH",1.45),("kTurnSlow",0.60),("kPH",0.10)]},
    {"id":"FU-M3","desc":"GP combo: kH=1.40 + kV=0.95 + kTurnSlow=0.55 + kPH=0.05",
     "track":2,"changes":[("kH",1.40),("kV",0.95),("kTurnSlow",0.55),("kPH",0.05)]},
    {"id":"FU-M4","desc":"F-ish combo: lookaheadMin=1.0 + kH=1.45 + throttleAlpha=0.70",
     "track":1,"changes":[("lookaheadMin",1.0),("kH",1.45),("throttleAlpha",0.70)]},
    {"id":"FU-M6","desc":"GP combo: lookaheadMin=1.5 + vMaxCap=7.0 + throttleAlpha=0.70",
     "track":2,"changes":[("lookaheadMin",1.5),("fixedInputCalib.vMaxCap",7.0),("throttleAlpha",0.70)]},
    {"id":"FU-M8","desc":"F-ish obstacle: detourPathBlend 0.15→0.25 (tighter bypass on bowtie)",
     "track":1,"changes":[("detourPathBlend",0.25)]},
    {"id":"FU-M9","desc":"GP obstacle: detourPathBlend 0.15→0.25 (tighter bypass on GP)",
     "track":2,"changes":[("detourPathBlend",0.25)]},
    {"id":"FU-M11","desc":"GP: vObsSafe 2.3→1.8 (slower during bypass on GP)",
     "track":2,"changes":[("vObsSafe",1.8)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP N: New experiments — throttleAlpha combos (S-Curve proved +smoothness)
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-N2","desc":"GP throttleAlpha=0.75+betaHeading=0.25 (match S-Curve combo win)",
     "track":2,"changes":[("throttleAlpha",0.75),("betaHeading",0.25)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP O: New — kH push for GP (trend from F-ish suggests lower kH wins)
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-O1","desc":"GP kH 1.45→1.35 (continue F-ish trend on GP)",
     "track":2,"changes":[("kH",1.35)]},
    {"id":"FU-O2","desc":"GP kH 1.45→1.30 (aggressive — test GP lower bound)",
     "track":2,"changes":[("kH",1.30)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP P: Final additions — bypass tuning, betaSpeed, lookaheadScale, kPH
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-P1","desc":"GP bypassMinScale→0.65 (copy F-ish overnight KEEP P4-F14 +1)",
     "track":2,"changes":[("bypassMinScale",0.65)]},
    {"id":"FU-P2","desc":"F-ish bypassMinScale 0.65→0.50 (minimize detour = less off-track penalty)",
     "track":1,"changes":[("bypassMinScale",0.50)]},
    {"id":"FU-P3","desc":"F-ish betaSpeed 0.15→0.10 (less speed smoothing on bowtie — unexplored)",
     "track":1,"changes":[("betaSpeed",0.10)]},
    {"id":"FU-P4","desc":"F-ish lookaheadScale→0.95 (copy GP overnight KEEP H25 to F-ish)",
     "track":1,"changes":[("fixedInputCalib.lookaheadScale",0.95)]},
    {"id":"FU-P5","desc":"F-ish kPH 0.15→0.20 (push further from overnight KEEP P4-H60 +9acc)",
     "track":1,"changes":[("kPH",0.20)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP Q: Push winning params further + cross-apply F-ish wins to GP
    # Baseline: 7032 (9 KEEPs from rerun_fgp complete)
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-Q1","desc":"F-ish vMaxCap 5.0→4.5 (push lower ceiling after +2 win)",
     "track":1,"changes":[("fixedInputCalib.vMaxCap",4.5)]},
    {"id":"FU-Q2","desc":"F-ish vMaxCap 5.0→4.0 (aggressive lower ceiling on bowtie)",
     "track":1,"changes":[("fixedInputCalib.vMaxCap",4.0)]},
    {"id":"FU-Q3","desc":"F-ish detourPathBlend 0.25→0.35 (push tighter bypass after +1 win)",
     "track":1,"changes":[("detourPathBlend",0.35)]},
    {"id":"FU-Q4","desc":"F-ish bypassMinScale 0.50→0.40 (push minimal detour further after +1 win)",
     "track":1,"changes":[("bypassMinScale",0.40)]},
    {"id":"FU-Q5","desc":"F-ish lookaheadScale 0.95→0.90 (push shorter horizon after +1 win)",
     "track":1,"changes":[("fixedInputCalib.lookaheadScale",0.90)]},
    {"id":"FU-Q6","desc":"F-ish steeringScale 0.57→0.55 (tighter steering — GP has 0.50, explore gap)",
     "track":1,"changes":[("steeringScale",0.55)]},
    {"id":"FU-Q7","desc":"F-ish kTurnSlow 0.65→0.70 (push earlier slowdown further after win)",
     "track":1,"changes":[("kTurnSlow",0.70)]},
    {"id":"FU-Q8","desc":"F-ish kV→0.95 (match S-Curve win — unexplored on F-ish)",
     "track":1,"changes":[("kV",0.95)]},
    {"id":"FU-Q9","desc":"F-ish kH→1.30 (push below kept 1.35 — was collision at 1.25, try one step)",
     "track":1,"changes":[("kH",1.30)]},
    {"id":"FU-Q10","desc":"F-ish betaHeading→0.25 (match S-Curve win — not tried on F-ish solo)",
     "track":1,"changes":[("betaHeading",0.25)]},
    {"id":"FU-Q11","desc":"GP vMaxCap 6.0→5.5 (apply F-ish vMaxCap strategy to GP long straights)",
     "track":2,"changes":[("fixedInputCalib.vMaxCap",5.5)]},
    {"id":"FU-Q12","desc":"GP vMaxCap 6.0→5.0 (aggressive — match F-ish winning value on GP)",
     "track":2,"changes":[("fixedInputCalib.vMaxCap",5.0)]},
    {"id":"FU-Q13","desc":"GP bypassMinScale→0.50 (copy F-ish P2 win — P1 tried 0.65 and rejected)",
     "track":2,"changes":[("bypassMinScale",0.50)]},
    {"id":"FU-Q14","desc":"GP detourPathBlend→0.25 (copy F-ish M8 win on GP)",
     "track":2,"changes":[("detourPathBlend",0.25)]},
    {"id":"FU-Q15","desc":"GP steeringScale 0.50→0.48 (push further after D4 +1 win)",
     "track":2,"changes":[("fixedInputCalib.steeringScale",0.48)]},
    {"id":"FU-Q16","desc":"GP lookaheadScale 0.95→0.90 (push shorter horizon on GP)",
     "track":2,"changes":[("fixedInputCalib.lookaheadScale",0.90)]},
    {"id":"FU-Q17","desc":"GP kTurnSlow→0.60 (B4 was all-zeros bug — retry cleanly)",
     "track":2,"changes":[("kTurnSlow",0.60)]},
    {"id":"FU-Q18","desc":"GP kH→1.40 (between current 1.45 and F-ish 1.35 — small step)",
     "track":2,"changes":[("kH",1.40)]},
    {"id":"FU-Q19","desc":"F-ish kPH→0.12 (between current 0.15 and GP kept 0.05 — explore direction)",
     "track":1,"changes":[("kPH",0.12)]},
    {"id":"FU-Q20","desc":"GP kPH→0.03 (push below kept 0.05 — very low prop heading on GP)",
     "track":2,"changes":[("kPH",0.03)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # ══  OVERNIGHT BATCH — baseline 7036 (2026-04-08, bypassMinScale→0.65)  ══
    # ═══════════════════════════════════════════════════════════════════════════

    # ── GROUP R: F-ish detourPathBlend push (won +3 at 0.35, push further) ───
    {"id":"FU-R1","desc":"F-ish detourPathBlend 0.35→0.40 (small push after +3 win)",
     "track":1,"changes":[("detourPathBlend",0.40)]},
    {"id":"FU-R2","desc":"F-ish detourPathBlend 0.35→0.45 (medium push — less off-track during bypass)",
     "track":1,"changes":[("detourPathBlend",0.45)]},
    {"id":"FU-R3","desc":"F-ish detourPathBlend 0.35→0.50 (aggressive — nearly on-track bypass)",
     "track":1,"changes":[("detourPathBlend",0.50)]},
    {"id":"FU-R4","desc":"F-ish detourPathBlend 0.35→0.55 (very aggressive bypass blend)",
     "track":1,"changes":[("detourPathBlend",0.55)]},
    {"id":"FU-R5","desc":"F-ish detourPathBlend 0.35→0.60 (upper bound test — where does blend stop helping?)",
     "track":1,"changes":[("detourPathBlend",0.60)]},

    # ── GROUP R (continued): More F-ish detourPathBlend steps ─────────────────
    {"id":"FU-R6","desc":"F-ish detourPathBlend 0.35→0.65 (aggressive upper limit — where does blend stop helping?)",
     "track":1,"changes":[("detourPathBlend",0.65)]},
    {"id":"FU-R7","desc":"F-ish detourPathBlend fine: 0.35→0.38 (micro between kept 0.35 and 0.40)",
     "track":1,"changes":[("detourPathBlend",0.38)]},
    {"id":"FU-R8","desc":"F-ish detourPathBlend fine: 0.35→0.42 (between 0.40 and 0.45 — narrow peak)",
     "track":1,"changes":[("detourPathBlend",0.42)]},
    {"id":"FU-R9","desc":"F-ish detourPathBlend fine: 0.35→0.48 (between 0.45 and 0.50 — narrow peak)",
     "track":1,"changes":[("detourPathBlend",0.48)]},

    # ── GROUP S: F-ish kPH push — never tried below 0.12 with correct baseline ─
    # Trend: 0.15→0.12 was +1 (Q19). GP sweet spot is 0.05. Does F-ish follow same trend?
    {"id":"FU-S1","desc":"F-ish kPH 0.12→0.10 (next step lower — GP sweet spot is 0.05, test direction)",
     "track":1,"changes":[("kPH",0.10)]},
    {"id":"FU-S2","desc":"F-ish kPH 0.12→0.09 (fine-tune between 0.10 and 0.08)",
     "track":1,"changes":[("kPH",0.09)]},
    {"id":"FU-S3","desc":"F-ish kPH 0.12→0.08 (push further toward GP direction)",
     "track":1,"changes":[("kPH",0.08)]},
    {"id":"FU-S4","desc":"F-ish kPH 0.12→0.06 (approach GP level — does F-ish tolerate very low kPH?)",
     "track":1,"changes":[("kPH",0.06)]},
    {"id":"FU-S5","desc":"F-ish kPH 0.12→0.05 (match GP sweet spot exactly — full convergence test)",
     "track":1,"changes":[("kPH",0.05)]},

    # ── GROUP T: S-Curve obstacle params — NEVER TRIED ON S-CURVE ─────────────
    # detourPathBlend and bypassMinScale both won on F-ish — test if S-Curve benefits.
    # S-Curve kPH/kTurnSlow/vSoft/steeringScale/lookaheadScale all locked (tried + rejected).
    {"id":"FU-T1","desc":"S-Curve detourPathBlend 0.15→0.20 (step 1 — test bypass blend on S-Curve obstacles)",
     "track":0,"changes":[("detourPathBlend",0.20)]},
    {"id":"FU-T2","desc":"S-Curve detourPathBlend 0.15→0.25 (step 2 — match first F-ish win value)",
     "track":0,"changes":[("detourPathBlend",0.25)]},
    {"id":"FU-T3","desc":"S-Curve detourPathBlend 0.15→0.35 (step 3 — match F-ish current sweet spot)",
     "track":0,"changes":[("detourPathBlend",0.35)]},
    {"id":"FU-T4","desc":"S-Curve detourPathBlend 0.15→0.45 (aggressive — test if S-Curve tolerates high blend)",
     "track":0,"changes":[("detourPathBlend",0.45)]},
    {"id":"FU-T5","desc":"S-Curve bypassMinScale 0.75→0.65 (step 1 — match F-ish overnight KEEP P4-F14)",
     "track":0,"changes":[("bypassMinScale",0.65)]},
    {"id":"FU-T6","desc":"S-Curve bypassMinScale 0.75→0.50 (step 2 — match F-ish current sweet spot)",
     "track":0,"changes":[("bypassMinScale",0.50)]},
    {"id":"FU-T7","desc":"S-Curve bypassMinScale 0.75→0.40 (aggressive — does S-Curve benefit from tighter aim?)",
     "track":0,"changes":[("bypassMinScale",0.40)]},

    # ── GROUP U: GP solo fine-tuning — genuine unexplored values ──────────────
    # GP KEEPs sit at sweet-spot edges. Micro-tune to find true peaks.
    # NOTE: dPB, bypassMinScale, vSoft, kTurnSlow, alphaOffset ALL locked on GP.
    {"id":"FU-U1","desc":"GP kH 1.45→1.44 (micro: between kept 1.45 and next test 1.43 — narrow the sweet spot)",
     "track":2,"changes":[("kH",1.44)]},
    {"id":"FU-U2","desc":"GP kH 1.45→1.43 (micro: kept=1.45, rejected=1.40 — find exact peak)",
     "track":2,"changes":[("kH",1.43)]},
    {"id":"FU-U3","desc":"GP steeringScale 0.50→0.49 (micro: kept=0.50, rejected=0.48 — narrow peak)",
     "track":2,"changes":[("fixedInputCalib.steeringScale",0.49)]},
    {"id":"FU-U4","desc":"GP vMaxCap 5.5→5.4 (micro: kept=5.5, rejected=5.0 — find lower bound)",
     "track":2,"changes":[("fixedInputCalib.vMaxCap",5.4)]},
    {"id":"FU-U5","desc":"GP vMaxCap 5.5→5.3 (larger step — where does ceiling start to hurt accuracy?)",
     "track":2,"changes":[("fixedInputCalib.vMaxCap",5.3)]},
    {"id":"FU-U6","desc":"GP kPH 0.05→0.045 (micro between kept 0.05 and rejected 0.04)",
     "track":2,"changes":[("kPH",0.045)]},
    {"id":"FU-U7","desc":"GP kPH 0.05→0.04 (retry solo cleanly — 0.03 was rejected, 0.04 never tried solo)",
     "track":2,"changes":[("kPH",0.04)]},
    {"id":"FU-U8","desc":"GP betaSpeed 0.10→0.08 (BELOW default — unexplored direction, faster speed response)",
     "track":2,"changes":[("betaSpeed",0.08)]},
    {"id":"FU-U9","desc":"GP betaSpeed 0.10→0.05 (aggressive below-default — test very fast speed response on GP)",
     "track":2,"changes":[("betaSpeed",0.05)]},
    {"id":"FU-U10","desc":"GP betaHeading 0.25→0.30 (above kept 0.25 — more heading smoothing on GP; untried direction)",
     "track":2,"changes":[("betaHeading",0.30)]},
    {"id":"FU-U11","desc":"GP betaHeading 0.25→0.20 (below kept 0.25 — less smoothing, faster heading response)",
     "track":2,"changes":[("betaHeading",0.20)]},
    {"id":"FU-U12","desc":"GP endApproachDist→4.0+endStopDist→1.5+endArmTicks→2 (apply F-ish endpoint fix — untested on GP)",
     "track":2,"changes":[("endApproachDist",4.0),("endStopDist",1.5),("endArmTicks",2)]},

    # ── GROUP V: F-ish vSoft exploration + remaining solos ─────────────────────
    # F-ish vSoft=0.65 (overnight KEEP). Explore both directions from correct baseline.
    {"id":"FU-V1","desc":"F-ish vSoft 0.65→0.60 (softer CT at low speed — smaller step from current 0.65)",
     "track":1,"changes":[("vSoft",0.60)]},
    {"id":"FU-V2","desc":"F-ish vSoft 0.65→0.55 (more aggressive — stronger CT threshold on bowtie)",
     "track":1,"changes":[("vSoft",0.55)]},
    {"id":"FU-V3","desc":"F-ish vSoft 0.65→0.70 (push higher — less CT at low speed; untried from correct baseline)",
     "track":1,"changes":[("vSoft",0.70)]},
    {"id":"FU-V4","desc":"F-ish kH 1.35→1.33 (micro between kept 1.35 and rejected 1.30 — exact sweet spot)",
     "track":1,"changes":[("kH",1.33)]},
    {"id":"FU-V5","desc":"F-ish bypassMinScale 0.65→0.55 (step 1 — mid between 0.65 safe and 0.50 collision)",
     "track":1,"changes":[("bypassMinScale",0.55)]},
    {"id":"FU-V6","desc":"F-ish bypassMinScale 0.65→0.50 (retest — was KEEP+1 but caused collision; try from clean 0.65 baseline)",
     "track":1,"changes":[("bypassMinScale",0.50)]},
    {"id":"FU-V7","desc":"F-ish bypassMinScale 0.65→0.45 (aggressive — only if 0.55 is safe)",
     "track":1,"changes":[("bypassMinScale",0.45)]},

    # ── GROUP W: F-ish 2-param combos (all using genuine unexplored values) ────
    {"id":"FU-W1","desc":"F-ish [dPB→0.45 + kPH→0.10] (bypass trend + heading reduction)",
     "track":1,"changes":[("detourPathBlend",0.45),("kPH",0.10)]},
    {"id":"FU-W2","desc":"F-ish [dPB→0.45 + bypassMinScale→0.45] (obstacle pair — both bypass params)",
     "track":1,"changes":[("detourPathBlend",0.45),("bypassMinScale",0.45)]},
    {"id":"FU-W3","desc":"F-ish [dPB→0.45 + kH→1.30] (bypass blend + heading reduction)",
     "track":1,"changes":[("detourPathBlend",0.45),("kH",1.30)]},
    {"id":"FU-W4","desc":"F-ish [dPB→0.50 + kPH→0.10] (higher bypass blend + heading reduction)",
     "track":1,"changes":[("detourPathBlend",0.50),("kPH",0.10)]},
    {"id":"FU-W5","desc":"F-ish [kPH→0.10 + kH→1.30] (double heading reduction — both heading params pushed)",
     "track":1,"changes":[("kPH",0.10),("kH",1.30)]},
    {"id":"FU-W6","desc":"F-ish [kPH→0.10 + bypassMinScale→0.45] (heading + tighter bypass min)",
     "track":1,"changes":[("kPH",0.10),("bypassMinScale",0.45)]},
    {"id":"FU-W7","desc":"F-ish [kH→1.30 + bypassMinScale→0.45] (heading reduction + tighter bypass aim)",
     "track":1,"changes":[("kH",1.30),("bypassMinScale",0.45)]},
    {"id":"FU-W8","desc":"F-ish [dPB→0.45 + vSoft→0.60] (bypass + softer CT at low speed)",
     "track":1,"changes":[("detourPathBlend",0.45),("vSoft",0.60)]},
    {"id":"FU-W9","desc":"F-ish [kPH→0.10 + vSoft→0.60] (heading reduction + softer CT — complementary pair)",
     "track":1,"changes":[("kPH",0.10),("vSoft",0.60)]},
    {"id":"FU-W10","desc":"F-ish [dPB→0.50 + bypassMinScale→0.45] (higher bypass blend + tighter min)",
     "track":1,"changes":[("detourPathBlend",0.50),("bypassMinScale",0.45)]},

    # ── GROUP X: GP 2-param combos (all genuine unexplored combinations) ───────
    # NOTE: GP dPB/bypassMinScale/vSoft/kTurnSlow all locked. Only fine-tune params used.
    {"id":"FU-X1","desc":"GP [kH→1.43 + steeringScale→0.49] (heading + steering micro fine-tune pair)",
     "track":2,"changes":[("kH",1.43),("fixedInputCalib.steeringScale",0.49)]},
    {"id":"FU-X2","desc":"GP [kH→1.43 + kPH→0.04] (double heading reduction — kH and kPH both pushed)",
     "track":2,"changes":[("kH",1.43),("kPH",0.04)]},
    {"id":"FU-X3","desc":"GP [steeringScale→0.49 + kPH→0.04] (steering fine-tune + heading-prop pair)",
     "track":2,"changes":[("fixedInputCalib.steeringScale",0.49),("kPH",0.04)]},
    {"id":"FU-X4","desc":"GP [vMaxCap→5.3 + steeringScale→0.49] (speed ceiling + steering fine-tune)",
     "track":2,"changes":[("fixedInputCalib.vMaxCap",5.3),("fixedInputCalib.steeringScale",0.49)]},
    {"id":"FU-X5","desc":"GP [vMaxCap→5.3 + kH→1.43] (speed ceiling + heading fine-tune)",
     "track":2,"changes":[("fixedInputCalib.vMaxCap",5.3),("kH",1.43)]},
    {"id":"FU-X6","desc":"GP [vMaxCap→5.3 + kPH→0.04] (speed ceiling + heading-prop reduction)",
     "track":2,"changes":[("fixedInputCalib.vMaxCap",5.3),("kPH",0.04)]},
    {"id":"FU-X7","desc":"GP [betaSpeed→0.05 + kPH→0.04] (speed smoothing below default + heading-prop pair)",
     "track":2,"changes":[("betaSpeed",0.05),("kPH",0.04)]},
    {"id":"FU-X8","desc":"GP [betaHeading→0.30 + steeringScale→0.49] (more heading smoothing + tighter steering)",
     "track":2,"changes":[("betaHeading",0.30),("fixedInputCalib.steeringScale",0.49)]},
    {"id":"FU-X9","desc":"GP [betaHeading→0.30 + kH→1.43] (more heading smoothing + heading reduction — synergy?)",
     "track":2,"changes":[("betaHeading",0.30),("kH",1.43)]},
    {"id":"FU-X10","desc":"S-Curve [dPB→0.35 + bypassMinScale→0.50] (S-Curve obstacle 2-param combo — if T-series wins)",
     "track":0,"changes":[("detourPathBlend",0.35),("bypassMinScale",0.50)]},

    # ── GROUP Y: 3-param combos ───────────────────────────────────────────────
    {"id":"FU-Y1","desc":"F-ish 3p [dPB→0.45 + kPH→0.10 + bypassMinScale→0.45] (obstacle+heading triple)",
     "track":1,"changes":[("detourPathBlend",0.45),("kPH",0.10),("bypassMinScale",0.45)]},
    {"id":"FU-Y2","desc":"F-ish 3p [dPB→0.45 + kH→1.30 + kPH→0.10] (bypass + double heading)",
     "track":1,"changes":[("detourPathBlend",0.45),("kH",1.30),("kPH",0.10)]},
    {"id":"FU-Y3","desc":"F-ish 3p [kH→1.30 + kPH→0.10 + bypassMinScale→0.45] (heading pair + bypass min)",
     "track":1,"changes":[("kH",1.30),("kPH",0.10),("bypassMinScale",0.45)]},
    {"id":"FU-Y4","desc":"F-ish 3p [dPB→0.50 + kPH→0.10 + bypassMinScale→0.45] (triple with higher dPB)",
     "track":1,"changes":[("detourPathBlend",0.50),("kPH",0.10),("bypassMinScale",0.45)]},
    {"id":"FU-Y5","desc":"F-ish 3p [dPB→0.45 + kPH→0.10 + vSoft→0.60] (bypass + heading + CT triple)",
     "track":1,"changes":[("detourPathBlend",0.45),("kPH",0.10),("vSoft",0.60)]},
    {"id":"FU-Y6","desc":"GP 3p [kH→1.43 + kPH→0.04 + steeringScale→0.49] (GP heading triple)",
     "track":2,"changes":[("kH",1.43),("kPH",0.04),("fixedInputCalib.steeringScale",0.49)]},
    {"id":"FU-Y7","desc":"GP 3p [vMaxCap→5.3 + steeringScale→0.49 + kH→1.43] (speed+steering+heading)",
     "track":2,"changes":[("fixedInputCalib.vMaxCap",5.3),("fixedInputCalib.steeringScale",0.49),("kH",1.43)]},
    {"id":"FU-Y8","desc":"GP 3p [vMaxCap→5.3 + kPH→0.04 + betaSpeed→0.05] (speed+heading+smoothing)",
     "track":2,"changes":[("fixedInputCalib.vMaxCap",5.3),("kPH",0.04),("betaSpeed",0.05)]},
    {"id":"FU-Y9","desc":"GP 3p [betaHeading→0.30 + kH→1.43 + steeringScale→0.49] (smoothing+heading triple)",
     "track":2,"changes":[("betaHeading",0.30),("kH",1.43),("fixedInputCalib.steeringScale",0.49)]},
    {"id":"FU-Y10","desc":"GP 3p [endApproachDist→4.0 + endStopDist→1.5 + betaSpeed→0.05] (endpoint+smoothing)",
     "track":2,"changes":[("endApproachDist",4.0),("endStopDist",1.5),("betaSpeed",0.05)]},

    # ── GROUP Z: 4-param combos ───────────────────────────────────────────────
    {"id":"FU-Z1","desc":"F-ish 4p [dPB→0.45+kPH→0.10+kH→1.30+bypassMinScale→0.45] (F-ish 4-param master)",
     "track":1,"changes":[("detourPathBlend",0.45),("kPH",0.10),("kH",1.30),("bypassMinScale",0.45)]},
    {"id":"FU-Z2","desc":"F-ish 4p [dPB→0.50+kPH→0.10+kH→1.30+bypassMinScale→0.45] (higher dPB master)",
     "track":1,"changes":[("detourPathBlend",0.50),("kPH",0.10),("kH",1.30),("bypassMinScale",0.45)]},
    {"id":"FU-Z3","desc":"F-ish 4p [dPB→0.45+kPH→0.10+kH→1.30+vSoft→0.60] (bypass+heading+CT 4-way)",
     "track":1,"changes":[("detourPathBlend",0.45),("kPH",0.10),("kH",1.30),("vSoft",0.60)]},
    {"id":"FU-Z4","desc":"GP 4p [kH→1.43+kPH→0.04+steeringScale→0.49+vMaxCap→5.3] (GP 4-param master)",
     "track":2,"changes":[("kH",1.43),("kPH",0.04),("fixedInputCalib.steeringScale",0.49),("fixedInputCalib.vMaxCap",5.3)]},
    {"id":"FU-Z5","desc":"GP 4p [kH→1.43+kPH→0.04+steeringScale→0.49+betaSpeed→0.05] (GP heading+smoothing 4-way)",
     "track":2,"changes":[("kH",1.43),("kPH",0.04),("fixedInputCalib.steeringScale",0.49),("betaSpeed",0.05)]},
    {"id":"FU-Z6","desc":"GP 4p [vMaxCap→5.3+kH→1.43+kPH→0.04+betaSpeed→0.05] (GP speed+heading+smoothing)",
     "track":2,"changes":[("fixedInputCalib.vMaxCap",5.3),("kH",1.43),("kPH",0.04),("betaSpeed",0.05)]},

    # ── GROUP AA: 5-6 param grand finale ──────────────────────────────────────
    {"id":"FU-AA1","desc":"F-ish 5p [dPB→0.45+bypassMinScale→0.45+kH→1.30+kPH→0.10+vSoft→0.60] (F-ish grand finale)",
     "track":1,"changes":[("detourPathBlend",0.45),("bypassMinScale",0.45),("kH",1.30),("kPH",0.10),("vSoft",0.60)]},
    {"id":"FU-AA2","desc":"F-ish 5p alt [dPB→0.50+bypassMinScale→0.45+kH→1.30+kPH→0.10+vSoft→0.60] (higher dPB finale)",
     "track":1,"changes":[("detourPathBlend",0.50),("bypassMinScale",0.45),("kH",1.30),("kPH",0.10),("vSoft",0.60)]},
    {"id":"FU-AA3","desc":"GP 5p [kH→1.43+kPH→0.04+steeringScale→0.49+vMaxCap→5.3+betaSpeed→0.05] (GP grand finale)",
     "track":2,"changes":[("kH",1.43),("kPH",0.04),("fixedInputCalib.steeringScale",0.49),("fixedInputCalib.vMaxCap",5.3),("betaSpeed",0.05)]},
    {"id":"FU-AA4","desc":"GP 6p [kH→1.43+kPH→0.04+steeringScale→0.49+vMaxCap→5.3+betaSpeed→0.05+betaHeading→0.30] (GP 6-param)",
     "track":2,"changes":[("kH",1.43),("kPH",0.04),("fixedInputCalib.steeringScale",0.49),("fixedInputCalib.vMaxCap",5.3),("betaSpeed",0.05),("betaHeading",0.30)]},
    {"id":"FU-AA5","desc":"S-Curve 2p [dPB→0.35+bypassMinScale→0.50] (S-Curve grand finale if T-series wins)",
     "track":0,"changes":[("detourPathBlend",0.35),("bypassMinScale",0.50)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # ══  FW BATCH — forwardWindow & backWindow (never tried on any track)    ══
    # ══  Baseline: 7040  (2026-04-08, Overnight 2.0 complete)               ══
    # ══  Default: forwardWindow=15, backWindow=2 (global, no per-track CFG)  ══
    # ══  forwardWindow controls: nearest-point search range ahead + advance  ══
    # ══    detection threshold (line: delta <= forwardWindow + 2)            ══
    # ═══════════════════════════════════════════════════════════════════════════

    # ── GROUP FW-A: F-ish forwardWindow — bowtie crossover hypothesis ─────────
    # Smaller window may prevent locking onto wrong arm at crossover.
    # Larger window may improve post-bypass track rejoin.
    {"id":"FW-A1","desc":"F-ish forwardWindow 15→10 (smaller: reduce crossover confusion at bowtie intersection)",
     "track":1,"changes":[("forwardWindow",10)]},
    {"id":"FW-A2","desc":"F-ish forwardWindow 15→8 (aggressive small: tighter nearest-point search on F-ish)",
     "track":1,"changes":[("forwardWindow",8)]},
    {"id":"FW-A3","desc":"F-ish forwardWindow 15→12 (micro step down: between current 15 and safer 10)",
     "track":1,"changes":[("forwardWindow",12)]},
    {"id":"FW-A4","desc":"F-ish forwardWindow 15→20 (larger: better post-bypass rejoin, wider search ahead)",
     "track":1,"changes":[("forwardWindow",20)]},
    {"id":"FW-A5","desc":"F-ish forwardWindow 15→25 (aggressive large: maximum look-ahead on F-ish)",
     "track":1,"changes":[("forwardWindow",25)]},

    # ── GROUP FW-B: GP forwardWindow ──────────────────────────────────────────
    # GP is an oval — no crossover risk. Larger window may improve curve tracking.
    {"id":"FW-B1","desc":"GP forwardWindow 15→20 (larger: smoother nearest-point on GP curves)",
     "track":2,"changes":[("forwardWindow",20)]},
    {"id":"FW-B2","desc":"GP forwardWindow 15→25 (aggressive large: maximum look-ahead on GP oval)",
     "track":2,"changes":[("forwardWindow",25)]},
    {"id":"FW-B3","desc":"GP forwardWindow 15→10 (smaller: tighter search on GP — does it help or hurt?)",
     "track":2,"changes":[("forwardWindow",10)]},

    # ── GROUP FW-C: S-Curve forwardWindow ─────────────────────────────────────
    # S-Curve obstacle params frozen, but forwardWindow is path tracking — safe to try.
    {"id":"FW-C1","desc":"S-Curve forwardWindow 15→20 (larger: better path tracking on S-bends)",
     "track":0,"changes":[("forwardWindow",20)]},
    {"id":"FW-C2","desc":"S-Curve forwardWindow 15→10 (smaller: tighter tracking on S-Curve segments)",
     "track":0,"changes":[("forwardWindow",10)]},

    # ── GROUP FW-D: backWindow on F-ish (also never tried per-track) ─────────
    # backWindow=2 default. Slightly more backward tolerance at crossover.
    {"id":"FW-D1","desc":"F-ish backWindow 2→3 (one step more backward tolerance at bowtie crossover)",
     "track":1,"changes":[("backWindow",3)]},
    {"id":"FW-D2","desc":"F-ish backWindow 2→4 (more backward tolerance: does it help crossover recovery?)",
     "track":1,"changes":[("backWindow",4)]},

    # ── GROUP FW-E: combos ────────────────────────────────────────────────────
    {"id":"FW-E1","desc":"F-ish [forwardWindow→10 + backWindow→3] (tighter forward + slightly wider backward)",
     "track":1,"changes":[("forwardWindow",10),("backWindow",3)]},
    {"id":"FW-E2","desc":"GP [forwardWindow→20 + backWindow→3] (wider search both directions on GP oval)",
     "track":2,"changes":[("forwardWindow",20),("backWindow",3)]},
    {"id":"FW-E3","desc":"F-ish [forwardWindow→8 + backWindow→4] (very tight forward, wider backward — crossover pair)",
     "track":1,"changes":[("forwardWindow",8),("backWindow",4)]},

]

# ── Main loop ──────────────────────────────────────────────────────────────────

def main():
    global ROLLING_BEST, CURRENT_SCORES, CFG_STATE

    total = len(EXPERIMENTS)
    start_best = ROLLING_BEST
    print(f"\nOttopia F-ish + GP Re-Run — {total} experiments")
    print(f"Baseline: rollingBest={ROLLING_BEST} (manually verified 2026-04-07)")
    print(f"  S-Curve:    acc={CURRENT_SCORES['S-Curve']['acc']} sm={CURRENT_SCORES['S-Curve']['smooth']}")
    print(f"  Figure-ish: acc={CURRENT_SCORES['Figure-ish']['acc']} sm={CURRENT_SCORES['Figure-ish']['smooth']}")
    print(f"  Grand Prix: acc={CURRENT_SCORES['Grand Prix']['acc']} sm={CURRENT_SCORES['Grand Prix']['smooth']}")
    print(f"No early-stop — running ALL {total} experiments\n")

    if not RESULTS_MD.exists():
        with open(RESULTS_MD, "w", encoding="utf-8") as f:
            f.write("# F-ish + GP Re-Run Results\n")
            f.write(f"> Started: {datetime.now().isoformat()}\n")
            f.write(f"> rollingBest at start: {ROLLING_BEST}\n")
            f.write(f"> Experiments: {total}\n\n")
            f.write("| # | Change | S-acc | S-sm | F-acc | F-sm | GP-acc | GP-sm | Total | \u0394 | Decision | Insight |\n")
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

        for i, exp in enumerate(EXPERIMENTS, 1):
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
                _git_commit(f"{exp_id}: {desc[:60]} | {target_name} {target_new-target_old:+d} | total={ROLLING_BEST}")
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
    main()
