"""
Follow-up experiment runner — Ottopia Controller.

Run AFTER overnight_run.py finishes (~85 experiments, ~8 hours).
Auto-loads final CFG_STATE from overnight_run as baseline.

Groups:
  A: Push F-ish kH further
  B: Push kTurnSlow further (all tracks)
  C: S-Curve deep-dive (least tuned track)
  D: GP push further
  E: lookaheadMin/Max per-track (never tested!)
  F: kCT per-track (never tested!)
  G: throttleAlpha per-track (smoothness gains)
  H: vMaxCap per-track (speed ceiling)
  I: kV push further
  J: vMin per-track
  K: betaHeading / maxSteerStep smoothness
  L: Combo experiments

Usage:
    cd homework/ottopia
    python followup_run.py

IMPORTANT: Only run AFTER overnight_run.py finishes.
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
RESULTS_MD    = BASE / "followup_results.md"
RESULTS_JSON  = BASE / "followup_results.json"
SIMULATOR_URL = "https://ottopia-tech.github.io/robot-path-tracker-challenge/"

TRACK_VALS  = {"S-Curve": "0", "Figure-ish": "1", "Grand Prix": "2"}
TRACK_LABEL = {0: "S-Curve", 1: "Figure-ish", 2: "Grand Prix"}

# ── Baseline — updated from overnight final ────────────────────────────────────
ROLLING_BEST = 7013

CURRENT_SCORES = {
    "S-Curve":    {"acc": 875, "smooth": 362},
    "Figure-ish": {"acc": 860, "smooth": 374},
    "Grand Prix":  {"acc": 866, "smooth": 376},
}

CFG_STATE = None  # auto-loaded from overnight_run at startup

# ── JS serialization ───────────────────────────────────────────────────────────

def _fmt(v):
    if isinstance(v, bool):   return "true" if v else "false"
    if isinstance(v, float):  return f"{v:.2f}"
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
        return { acc:vals[0], prog:vals[1], smooth:vals[2], bonus:vals[3],
                 total:vals.reduce((a,b)=>a+b,0),
                 collision:txt.includes('collision'), diverged:txt.includes('divergence') };
    }""")
    r["track"] = track_name
    return r

def _run_all_tracks(page, code):
    results = {}
    for name, val in TRACK_VALS.items():
        print(f"    {name:<14}", end=" ", flush=True)
        r = _inject_and_run(page, code, val, name)
        if r["acc"] == 0 and r["smooth"] == 0:
            time.sleep(2)
            r = _inject_and_run(page, code, val, name)
        r["total"] = r["acc"] + r.get("prog", 0) + r["smooth"] + r.get("bonus", 0)
        print(f"acc={r['acc']} sm={r['smooth']} total={r['total']}"
              + (" \U0001f4a5COLLISION" if r["collision"] else ""))
        results[name] = r
    return results

def _aggregate(results):    return sum(r["total"] for r in results.values())
def _has_collision(results): return any(r["collision"] or r["diverged"] for r in results.values())
def _progress_ok(results):  return all(r.get("acc", 0) > 0 for r in results.values())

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

# ── Experiments ────────────────────────────────────────────────────────────────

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
    {"id":"FU-A4","desc":"S-Curve kH →1.60 per-track (never isolated; global hurt -48)",
     "track":0,"changes":[("kH",1.60)]},
    {"id":"FU-A5","desc":"S-Curve kH →1.50 (push further if A4 kept)",
     "track":0,"changes":[("kH",1.50)]},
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
    {"id":"FU-B5","desc":"S-Curve kTurnSlow 0.50→0.55 (earlier slowdown on hairpins)",
     "track":0,"changes":[("kTurnSlow",0.55)]},
    {"id":"FU-B6","desc":"S-Curve kTurnSlow 0.50→0.45 (later slowdown — let it carry speed)",
     "track":0,"changes":[("kTurnSlow",0.45)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP C: S-Curve deep-dive (least tuned track — most potential)
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-C1","desc":"S-Curve kPH 0.25→0.15 (match F-ish winning kPH reduction)",
     "track":0,"changes":[("kPH",0.15)]},
    {"id":"FU-C2","desc":"S-Curve kPH →0.10 (push further if C1 kept)",
     "track":0,"changes":[("kPH",0.10)]},
    {"id":"FU-C3","desc":"S-Curve vSoft 0.80→0.70 (softer CT on hairpins — match F-ish)",
     "track":0,"changes":[("vSoft",0.70)]},
    {"id":"FU-C4","desc":"S-Curve vSoft 0.80→0.65 (aggressive softening on S-Curve)",
     "track":0,"changes":[("vSoft",0.65)]},
    {"id":"FU-C5","desc":"S-Curve steeringScale 0.62→0.57 (match F-ish kept value)",
     "track":0,"changes":[("steeringScale",0.57)]},
    {"id":"FU-C6","desc":"S-Curve betaSpeed 0.10→0.15 (faster speed on S-Curve — F-ish kept this)",
     "track":0,"changes":[("betaSpeed",0.15)]},
    {"id":"FU-C7","desc":"S-Curve Ndetect 3→2 (faster detection — F-ish and GP both kept this)",
     "track":0,"changes":[("Ndetect",2)]},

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
    # GROUP E: lookaheadMin per-track (NEVER TESTED — high potential)
    # Controls the minimum distance the robot looks ahead. Tighter = more
    # responsive to curves, looser = smoother on straights.
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-E1","desc":"S-Curve lookaheadMin 1.2→1.0 (tighter lookahead on hairpins)",
     "track":0,"changes":[("lookaheadMin",1.0)]},
    {"id":"FU-E2","desc":"S-Curve lookaheadMin 1.2→0.9 (very tight on S-turns)",
     "track":0,"changes":[("lookaheadMin",0.9)]},
    {"id":"FU-E3","desc":"F-ish lookaheadMin 1.2→1.0 (tighter on bowtie crossings)",
     "track":1,"changes":[("lookaheadMin",1.0)]},
    {"id":"FU-E4","desc":"GP lookaheadMin 1.2→1.5 (lookahead further on GP long straights)",
     "track":2,"changes":[("lookaheadMin",1.5)]},
    {"id":"FU-E5","desc":"GP lookaheadMin 1.2→1.8 (even further on GP)",
     "track":2,"changes":[("lookaheadMin",1.8)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP F: lookaheadMax per-track (NEVER TESTED)
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-F1","desc":"S-Curve lookaheadMax 4.5→3.5 (shorter max on hairpins)",
     "track":0,"changes":[("lookaheadMax",3.5)]},
    {"id":"FU-F2","desc":"S-Curve lookaheadMax 4.5→3.0 (tighter cap on S-Curve)",
     "track":0,"changes":[("lookaheadMax",3.0)]},
    {"id":"FU-F3","desc":"GP lookaheadMax 4.5→5.5 (further reach on GP long straights)",
     "track":2,"changes":[("lookaheadMax",5.5)]},
    {"id":"FU-F4","desc":"GP lookaheadMax 4.5→6.0 (very far on GP)",
     "track":2,"changes":[("lookaheadMax",6.0)]},
    {"id":"FU-F5","desc":"F-ish lookaheadMax 4.5→3.5 (tighter on bowtie)",
     "track":1,"changes":[("lookaheadMax",3.5)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP G: kCT per-track (NEVER TESTED — cross-track gain = 0.60 global)
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-G1","desc":"S-Curve kCT 0.60→0.70 (more aggressive CT correction on hairpins)",
     "track":0,"changes":[("kCT",0.70)]},
    {"id":"FU-G2","desc":"S-Curve kCT 0.60→0.80 (very aggressive CT on S-Curve)",
     "track":0,"changes":[("kCT",0.80)]},
    {"id":"FU-G3","desc":"S-Curve kCT 0.60→0.50 (less CT on S-Curve — reduce oscillation)",
     "track":0,"changes":[("kCT",0.50)]},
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
    # Higher = smoother speed transitions = better smoothness score
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-H1","desc":"S-Curve throttleAlpha 0.60→0.70 (smoother speed → better smoothness)",
     "track":0,"changes":[("throttleAlpha",0.70)]},
    {"id":"FU-H2","desc":"S-Curve throttleAlpha 0.60→0.80 (very smooth speed on S-Curve)",
     "track":0,"changes":[("throttleAlpha",0.80)]},
    {"id":"FU-H3","desc":"F-ish throttleAlpha 0.60→0.70 (smoother speed on bowtie)",
     "track":1,"changes":[("throttleAlpha",0.70)]},
    {"id":"FU-H4","desc":"F-ish throttleAlpha 0.60→0.80 (very smooth on F-ish)",
     "track":1,"changes":[("throttleAlpha",0.80)]},
    {"id":"FU-H5","desc":"GP throttleAlpha 0.60→0.70 (smoother speed on GP)",
     "track":2,"changes":[("throttleAlpha",0.70)]},
    {"id":"FU-H6","desc":"GP throttleAlpha 0.60→0.80 (very smooth on GP long straights)",
     "track":2,"changes":[("throttleAlpha",0.80)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP I: vMaxCap per-track (speed ceiling = 6.0 global)
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-I1","desc":"GP vMaxCap 6.0→7.0 (faster ceiling on GP long straights)",
     "track":2,"changes":[("fixedInputCalib.vMaxCap",7.0)]},
    {"id":"FU-I2","desc":"GP vMaxCap 6.0→8.0 (very fast ceiling on GP)",
     "track":2,"changes":[("fixedInputCalib.vMaxCap",8.0)]},
    {"id":"FU-I3","desc":"S-Curve vMaxCap 6.0→5.0 (slower ceiling on hairpins — more control)",
     "track":0,"changes":[("fixedInputCalib.vMaxCap",5.0)]},
    {"id":"FU-I4","desc":"S-Curve vMaxCap 6.0→4.5 (very slow ceiling on S-Curve)",
     "track":0,"changes":[("fixedInputCalib.vMaxCap",4.5)]},
    {"id":"FU-I5","desc":"F-ish vMaxCap 6.0→5.0 (slower ceiling on bowtie)",
     "track":1,"changes":[("fixedInputCalib.vMaxCap",5.0)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP J: kV push further
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-J1","desc":"S-Curve kV 0.95→1.00 (push further from kept 0.95)",
     "track":0,"changes":[("kV",1.00)]},
    {"id":"FU-J2","desc":"S-Curve kV →1.05 (push further if J1 kept)",
     "track":0,"changes":[("kV",1.05)]},
    {"id":"FU-J3","desc":"GP kV 0.90→0.95 (match S-Curve win on GP)",
     "track":2,"changes":[("kV",0.95)]},
    {"id":"FU-J4","desc":"F-ish kV 0.90→0.95 (more speed gain on bowtie)",
     "track":1,"changes":[("kV",0.95)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP K: Smoothness — betaHeading and maxSteerStep
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-K1","desc":"S-Curve betaHeading 0.30→0.25 (smoother heading filter on hairpins)",
     "track":0,"changes":[("betaHeading",0.25)]},
    {"id":"FU-K2","desc":"S-Curve betaHeading 0.30→0.20 (very smooth heading on S-Curve)",
     "track":0,"changes":[("betaHeading",0.20)]},
    {"id":"FU-K3","desc":"F-ish betaHeading 0.30→0.25 (smoother heading on bowtie)",
     "track":1,"changes":[("betaHeading",0.25)]},
    {"id":"FU-K4","desc":"S-Curve maxSteerStep 0.07→0.06 (smoother steering on S-Curve)",
     "track":0,"changes":[("maxSteerStep",0.06)]},
    {"id":"FU-K5","desc":"F-ish maxSteerStep 0.07→0.06 (smoother steering on bowtie)",
     "track":1,"changes":[("maxSteerStep",0.06)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP L: vMin per-track
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-L1","desc":"S-Curve vMin 0.35→0.25 (slower minimum speed in tight S-turns)",
     "track":0,"changes":[("vMin",0.25)]},
    {"id":"FU-L2","desc":"GP vMin 0.35→0.40 (faster minimum on GP — never slows too much)",
     "track":2,"changes":[("vMin",0.40)]},
    {"id":"FU-L3","desc":"F-ish vMin 0.35→0.25 (slower minimum on bowtie crossing)",
     "track":1,"changes":[("vMin",0.25)]},

    # ═══════════════════════════════════════════════════════════════════════════
    # GROUP M: Combo experiments — chain best overnight KEEPs
    # ═══════════════════════════════════════════════════════════════════════════
    {"id":"FU-M1","desc":"F-ish combo: kH=1.45 + kTurnSlow=0.60 + kPH=0.10",
     "track":1,"changes":[("kH",1.45),("kTurnSlow",0.60),("kPH",0.10)]},
    {"id":"FU-M2","desc":"S-Curve combo: kH=1.60 + kPH=0.15 + kTurnSlow=0.55 + kV=1.00",
     "track":0,"changes":[("kH",1.60),("kPH",0.15),("kTurnSlow",0.55),("kV",1.00)]},
    {"id":"FU-M3","desc":"GP combo: kH=1.40 + kV=0.95 + kTurnSlow=0.55 + kPH=0.05",
     "track":2,"changes":[("kH",1.40),("kV",0.95),("kTurnSlow",0.55),("kPH",0.05)]},
    {"id":"FU-M4","desc":"F-ish combo: lookaheadMin=1.0 + kH=1.45 + throttleAlpha=0.70",
     "track":1,"changes":[("lookaheadMin",1.0),("kH",1.45),("throttleAlpha",0.70)]},
    {"id":"FU-M5","desc":"S-Curve combo: lookaheadMin=1.0 + kCT=0.70 + kTurnSlow=0.55",
     "track":0,"changes":[("lookaheadMin",1.0),("kCT",0.70),("kTurnSlow",0.55)]},
    {"id":"FU-M6","desc":"GP combo: lookaheadMin=1.5 + vMaxCap=7.0 + throttleAlpha=0.70",
     "track":2,"changes":[("lookaheadMin",1.5),("fixedInputCalib.vMaxCap",7.0),("throttleAlpha",0.70)]},
    {"id":"FU-M7","desc":"All tracks smoothness combo: S-Curve throttleAlpha=0.75 + betaHeading=0.25",
     "track":0,"changes":[("throttleAlpha",0.75),("betaHeading",0.25)]},
    {"id":"FU-M8","desc":"F-ish obstacle: detourPathBlend 0.15→0.25 (tighter bypass on bowtie)",
     "track":1,"changes":[("detourPathBlend",0.25)]},
    {"id":"FU-M9","desc":"GP obstacle: detourPathBlend 0.15→0.25 (tighter bypass on GP)",
     "track":2,"changes":[("detourPathBlend",0.25)]},
    {"id":"FU-M10","desc":"F-ish: vObsSafe 2.3→1.8 (slower during bypass on bowtie)",
     "track":1,"changes":[("vObsSafe",1.8)]},
    {"id":"FU-M11","desc":"GP: vObsSafe 2.3→1.8 (slower during bypass on GP)",
     "track":2,"changes":[("vObsSafe",1.8)]},

]

# ── Main loop ──────────────────────────────────────────────────────────────────

def main():
    global ROLLING_BEST, CURRENT_SCORES, CFG_STATE

    # Auto-load final CFG_STATE from overnight_run
    try:
        import overnight_run as on
        CFG_STATE = copy.deepcopy(on.CFG_STATE)
        print(f"Loaded CFG_STATE from overnight_run.py")
        print(f"  {CFG_STATE}")
    except Exception as e:
        print(f"WARNING: Could not load overnight CFG_STATE: {e}")
        print("  Using hardcoded fallback!")
        CFG_STATE = {
            0: {"fixedInputCalib": {"alphaOffset": -0.10}, "kV": 0.95},
            1: {"vSoft": 0.65, "endApproachDist": 4.0, "endStopDist": 1.5,
                "endArmTicks": 2, "betaSpeed": 0.15, "kH": 1.55, "kPH": 0.15,
                "steeringScale": 0.57, "kTurnSlow": 0.55, "Ndetect": 2},
            2: {"kH": 1.45, "kPH": 0.10, "betaHeading": 0.25, "Ndetect": 2,
                "fixedInputCalib": {"steeringScale": 0.52, "alphaOffset": -0.10,
                                    "lookaheadScale": 0.95}},
        }

    total = len(EXPERIMENTS)
    print(f"\nOttopia Follow-Up Runner — {total} experiments queued")
    print(f"Starting rollingBest: {ROLLING_BEST}")
    print(f"No early-stop — running ALL {total} experiments\n")

    if not RESULTS_MD.exists():
        with open(RESULTS_MD, "w", encoding="utf-8") as f:
            f.write("# Follow-Up Session Results\n")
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

        for i, exp in enumerate(EXPERIMENTS, 1):
            exp_id = exp["id"]
            desc   = exp["desc"]
            track  = exp["track"]
            label  = TRACK_LABEL[track]

            print(f"\n{'='*70}")
            print(f"[{i}/{total}] {exp_id} \u2014 {label}")
            print(f"  {desc}")
            print(f"  rollingBest={ROLLING_BEST}  consec_rejects={consec_rejects}  kept={kept_count}")

            try:
                new_cfg  = _apply_changes(CFG_STATE, track, exp["changes"])
                new_code = _patch_controller(base_code, new_cfg)
            except ValueError as e:
                print(f"  \u26a0\ufe0f  SKIP: {e}")
                _log(exp_id, desc,
                     {t: {"acc":0,"smooth":0,"total":0,"collision":False,"diverged":False}
                      for t in TRACK_VALS}, 0, 0, "\u26a0\ufe0f SKIP", str(e))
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
                decision = "\u274c REJECT(COLLISION)"
                CONTROLLER.write_text(_patch_controller(base_code, CFG_STATE), encoding="utf-8")
                consec_rejects += 1
            elif not _progress_ok(results):
                decision = "\u274c REJECT(PROGRESS)"
                CONTROLLER.write_text(_patch_controller(base_code, CFG_STATE), encoding="utf-8")
                consec_rejects += 1
            elif target_new > target_old:
                decision = "\u2705 KEEP"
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
                decision = "\u274c REJECT"
                CONTROLLER.write_text(_patch_controller(base_code, CFG_STATE), encoding="utf-8")
                consec_rejects += 1

            insight = _make_insight(results, delta, decision)
            _log(exp_id, desc, results, total_score, delta, decision, insight)
            print(f"  \u2192 {decision}  total={total_score}  \u0394{delta:+d}  rollingBest={ROLLING_BEST}")

        browser.close()

    start_best = 7013
    summary = (
        f"\n> **Session ended:** {datetime.now().isoformat()}\n"
        f"> **Final rollingBest:** {ROLLING_BEST} "
        f"(gain {ROLLING_BEST - start_best:+d} vs overnight 7013)\n"
        f"> **Kept:** {kept_count}  |  **Tried:** {i}\n"
    )
    with open(RESULTS_MD, "a", encoding="utf-8") as f:
        f.write(summary)
    print(f"\n{'='*70}")
    print(f"DONE. rollingBest={ROLLING_BEST}  gain={ROLLING_BEST-start_best:+d}  kept={kept_count}/{i}")


if __name__ == "__main__":
    main()
