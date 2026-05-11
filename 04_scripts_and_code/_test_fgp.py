import sys, time
sys.path.insert(0, '.')
from rerun_fgp import CONTROLLER, TRACK_VALS, SIMULATOR_URL
from playwright.sync_api import sync_playwright

code = CONTROLLER.read_text(encoding='utf-8')
print("Running Figure-ish — bypassMinScale check:")
for i, line in enumerate(code.split('\n'), 1):
    if 'bypassMinScale' in line and '//' not in line[:20]:
        print(f"  line {i}: {line.strip()}")

with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=False, args=['--start-maximized'])
    ctx = browser.new_context(viewport={'width': 1600, 'height': 900})
    page = ctx.new_page()
    page.goto(SIMULATOR_URL)
    page.wait_for_load_state('networkidle')
    time.sleep(2)

    # Inject code
    page.evaluate("""(c) => {
        const ed = document.getElementById('codeEditor');
        ed.value = c;
        ed.dispatchEvent(new Event('input', {bubbles:true}));
        ed.dispatchEvent(new Event('change', {bubbles:true}));
    }""", code)
    time.sleep(1.5)

    # Select Figure-ish
    page.evaluate("""(v) => {
        const w = document.getElementById('wizard');
        if (w) w.style.display = 'none';
        const sel = document.getElementById('trackSelect');
        sel.value = v;
        sel.dispatchEvent(new Event('change', {bubbles:true}));
    }""", TRACK_VALS['Figure-ish'])
    time.sleep(0.5)
    page.evaluate("() => document.getElementById('startRunBtn').click()")

    # Wait for finish
    for _ in range(50):
        time.sleep(3)
        done = page.evaluate("() => document.getElementById('startRunBtn').textContent.includes('\u25ba')")
        if done:
            break

    time.sleep(1.5)

    # Read ALL page info
    info = page.evaluate("""() => {
        const vals = Array.from(document.querySelectorAll('.rr-val')).map(e => e.textContent.trim());
    const pageText = document.body.innerText || '';
        const collision = txt.includes('collision') || pageText.includes('COLLISION') || vals.length > 4;
        return { acc:vals[0], prog:vals[1], smooth:vals[2], bonus:vals[3],
                 total:vals.reduce((a,b)=>a+b,0),
                 collision: collision, diverged:txt.includes('divergence'), allVals: vals };
    }""")

    print("=== Scores (rr-val):", info['vals'])
    print("=== result-summary:", repr(info['summary']))
    print("=== collision in page text:", info['hasCollision'])
    print("=== divergence in page text:", info['hasDivergence'])
    print("=== Page text snippet:")
    print(info['allText'][:800])

    page.screenshot(path='test_fgp.png')
    print("\nScreenshot saved: test_fgp.png")
    time.sleep(5)
    browser.close()
