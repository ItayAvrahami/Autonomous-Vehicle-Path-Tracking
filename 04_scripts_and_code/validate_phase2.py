"""
Phase 2 Sanity Validation — 3 new controllers vs baseline.

Loads each controller as-is (all new features OFF = default params),
runs all 3 tracks, and checks:
  - score ~7040 ± 15 (±15 to tolerate simulator variance)
  - zero collisions / divergences
  - progress == 700 (bonus == 400)

Usage:
    cd homework/ottopia
    python validate_phase2.py
"""

import sys
import time
from pathlib import Path
from playwright.sync_api import sync_playwright

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

BASE          = Path(__file__).parent
SIMULATOR_URL = "https://ottopia-tech.github.io/robot-path-tracker-challenge/"
TRACK_VALS    = {"S-Curve": "0", "Figure-ish": "1", "Grand Prix": "2"}
BASELINE      = 7040
TOLERANCE     = 15

CONTROLLERS = [
    ("baseline", BASE / "agent_controller_test.js"),
    ("PID+FF",   BASE / "agent_controller_pidff.js"),
    ("MPC",      BASE / "agent_controller_mpc.js"),
    ("Hybrid",   BASE / "agent_controller_hybrid.js"),
]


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


def validate_controller(page, name, path):
    code = path.read_text(encoding="utf-8")
    print(f"\n{'='*60}")
    print(f"  CONTROLLER: {name}  ({path.name})")
    print(f"{'='*60}")

    track_totals = {}
    all_pass = True

    for track_name, track_val in TRACK_VALS.items():
        print(f"  {track_name:<14}", end=" ", flush=True)
        r = _inject_and_run(page, code, track_val, track_name)

        # retry once on read failure
        if r.get("acc") is None or r.get("acc") == 0:
            print("⚠️  retry...", end=" ", flush=True)
            time.sleep(3)
            r = _inject_and_run(page, code, track_val, track_name)

        r["total"] = r["acc"] + r.get("prog", 0) + r["smooth"] + r.get("bonus", 0)
        track_totals[track_name] = r

        issues = []
        if r["collision"]:
            issues.append("COLLISION")
        if r["diverged"]:
            issues.append("DIVERGED")
        if r.get("prog", 0) < 700:
            issues.append(f"progress={r.get('prog',0)}<700")
        if r.get("bonus", 0) < 400:
            issues.append(f"bonus={r.get('bonus',0)}<400")

        status = "❌  " + " | ".join(issues) if issues else "✅"
        print(f"acc={r['acc']:3d}  sm={r['smooth']:3d}  prog={r.get('prog',0)}  bonus={r.get('bonus',0)}  total={r['total']}  {status}")

        if issues:
            all_pass = False

    grand_total = sum(v["total"] for v in track_totals.values())
    delta = grand_total - BASELINE
    within_tolerance = abs(delta) <= TOLERANCE

    print(f"\n  Grand total: {grand_total}  (baseline={BASELINE}, delta={delta:+d})")
    if within_tolerance and all_pass:
        print(f"  ✅ PASS — within ±{TOLERANCE} of baseline, no collisions")
    else:
        if not within_tolerance:
            print(f"  ❌ FAIL — score deviation {delta:+d} exceeds ±{TOLERANCE}")
        if not all_pass:
            print(f"  ❌ FAIL — collision or progress issue detected")

    return {
        "name": name,
        "grand_total": grand_total,
        "delta": delta,
        "within_tolerance": within_tolerance,
        "no_issues": all_pass,
        "pass": within_tolerance and all_pass,
        "tracks": track_totals,
    }


def main():
    print(f"\nPhase 2 Sanity Validation")
    print(f"Baseline target: {BASELINE} ± {TOLERANCE}")
    print(f"Checking {len(CONTROLLERS)} controllers × 3 tracks = {len(CONTROLLERS)*3} runs\n")

    results = []

    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto(SIMULATOR_URL)
        page.wait_for_load_state("networkidle")
        time.sleep(2)

        for name, path in CONTROLLERS:
            if not path.exists():
                print(f"\n⚠️  SKIP {name} — file not found: {path}")
                continue
            r = validate_controller(page, name, path)
            results.append(r)

        browser.close()

    # Summary
    print(f"\n{'='*60}")
    print("PHASE 2 VALIDATION SUMMARY")
    print(f"{'='*60}")
    all_passed = True
    for r in results:
        status = "✅ PASS" if r["pass"] else "❌ FAIL"
        print(f"  {r['name']:<10}  total={r['grand_total']}  delta={r['delta']:+d}  {status}")
        if not r["pass"]:
            all_passed = False

    print()
    if all_passed:
        print("✅ ALL CONTROLLERS PASS — ready to proceed to Phase 3")
    else:
        print("❌ SOME CONTROLLERS FAILED — debug before Phase 3")

    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
