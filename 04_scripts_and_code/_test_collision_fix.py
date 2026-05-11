import sys, time
sys.path.insert(0, '.')
from rerun_fgp import CONTROLLER, TRACK_VALS, SIMULATOR_URL, _inject_and_run, _has_collision
from playwright.sync_api import sync_playwright

code = CONTROLLER.read_text(encoding='utf-8')
print("=== Collision Detection Fix Verification ===")
print("Controller bypassMinScale lines:")
for i, line in enumerate(code.split('\n'), 1):
    if 'bypassMinScale' in line and i < 200:
        print(f"  line {i}: {line.strip()}")
print()

with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=False, args=['--start-maximized'])
    ctx = browser.new_context(viewport={'width': 1600, 'height': 900})
    page = ctx.new_page()
    page.goto(SIMULATOR_URL)
    page.wait_for_load_state('networkidle')
    time.sleep(2)

    results = {}
    for track_name, track_val in TRACK_VALS.items():
        print(f"Running {track_name}...")
        r = _inject_and_run(page, code, track_val, track_name)
        results[track_name] = r
        print(f"  acc={r['acc']} smooth={r['smooth']} bonus={r.get('bonus',0)} collision={r['collision']} diverged={r['diverged']}")
        if r['collision']:
            print(f"  *** COLLISION DETECTED *** (fix is working)")
        time.sleep(2)

    print()
    print("=== SUMMARY ===")
    has_col = _has_collision(results)
    total = sum(r['acc'] + r.get('prog',0) + r['smooth'] + r.get('bonus',0) for r in results.values())
    print(f"Any collision: {has_col}")
    print(f"Total score (excl penalty): {total}")
    for name, r in results.items():
        status = "💥COLLISION" if r['collision'] else "✅OK"
        print(f"  {name}: acc={r['acc']} sm={r['smooth']} bonus={r.get('bonus',0)} {status}")

    time.sleep(5)
    browser.close()
