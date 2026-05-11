"""Diagnostic: open simulator, check DOM elements, inject code, click run, read result."""
import time, sys
from playwright.sync_api import sync_playwright

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

SIMULATOR_URL = "https://ottopia-tech.github.io/robot-path-tracker-challenge/"

with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=False)
    page = browser.new_page()
    page.set_viewport_size({"width": 1600, "height": 900})
    page.goto(SIMULATOR_URL)
    page.wait_for_load_state("networkidle")
    time.sleep(3)

    # 1. Check key DOM elements
    btn_text = page.evaluate("""() => {
        const b = document.getElementById('startRunBtn');
        return b ? b.textContent.trim() : 'NOT FOUND';
    }""")
    print("startRunBtn text:", repr(btn_text))

    rr_vals = page.evaluate("""() =>
        Array.from(document.querySelectorAll('.rr-val')).map(e => e.textContent.trim())
    """)
    print("rr-val elements:", rr_vals)

    summary = page.evaluate("""() => {
        const el = document.querySelector('.result-summary');
        return el ? el.textContent.trim() : 'NOT FOUND';
    }""")
    print("result-summary:", repr(summary))

    editor = page.evaluate("""() => {
        const ed = document.getElementById('codeEditor');
        return ed ? 'FOUND (len=' + ed.value.length + ')' : 'NOT FOUND';
    }""")
    print("codeEditor:", editor)

    track_sel = page.evaluate("""() => {
        const sel = document.getElementById('trackSelect');
        return sel ? 'FOUND value=' + sel.value : 'NOT FOUND';
    }""")
    print("trackSelect:", track_sel)

    # 2. Read pre-state
    def page_state():
        vals = page.evaluate("""() =>
            Array.from(document.querySelectorAll('.rr-val')).map(e => e.textContent.trim()).join(',')
        """)
        summ = page.evaluate("""() => {
            const el = document.querySelector('.result-summary');
            return el ? el.textContent.trim() : '';
        }""")
        return vals + "|" + summ

    pre = page_state()
    print("\nPre-click state:", repr(pre))

    # 3. Read current controller code from editor and inject it back (no change)
    code = page.evaluate("() => document.getElementById('codeEditor').value")
    print("Current code length:", len(code))

    page.evaluate("""(c) => {
        const ed = document.getElementById('codeEditor');
        ed.value = c;
        ed.dispatchEvent(new Event('input', {bubbles:true}));
        ed.dispatchEvent(new Event('change', {bubbles:true}));
    }""", code)
    time.sleep(1.5)

    # Select track 0 (S-Curve)
    page.evaluate("""() => {
        const w = document.getElementById('wizard');
        if (w) w.style.display = 'none';
        const sel = document.getElementById('trackSelect');
        sel.value = '0';
        sel.dispatchEvent(new Event('change', {bubbles:true}));
    }""")
    time.sleep(0.5)

    # Click run
    page.evaluate("() => document.getElementById('startRunBtn').click()")
    print("Clicked run. Waiting up to 30s...")

    for i in range(10):
        time.sleep(3)
        btn_now = page.evaluate("""() => document.getElementById('startRunBtn').textContent.trim()""")
        post = page_state()
        print(f"  t={3*(i+1)}s  btn={repr(btn_now)}  state={repr(post[:80])}")
        if btn_now == btn_text:  # returned to original state
            print("  -> Run complete (button returned)")
            break

    post = page_state()
    print("\nPost-click state:", repr(post))
    print("State CHANGED:", pre != post)

    # Read scores
    scores = page.evaluate("""() => {
        const vals = Array.from(document.querySelectorAll('.rr-val')).map(e => parseInt(e.textContent) || 0);
        const txt = (document.querySelector('.result-summary') || {}).textContent || '';
        return {vals: vals, summary: txt.trim()};
    }""")
    print("Scores:", scores)

    browser.close()
    print("\nDIAGNOSTIC COMPLETE")
