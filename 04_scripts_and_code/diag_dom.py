"""Find the actual DOM selectors for score results in the simulator."""
import time, sys, json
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

    # Inject minimal valid controller that should complete fast
    code = page.evaluate("() => document.getElementById('codeEditor').value")
    print("Editor code length:", len(code))

    # Set track 0, click run, wait for completion
    page.evaluate("""() => {
        const w = document.getElementById('wizard');
        if (w) w.style.display = 'none';
        const sel = document.getElementById('trackSelect');
        sel.value = '0';
        sel.dispatchEvent(new Event('change', {bubbles:true}));
    }""")
    time.sleep(0.5)

    page.evaluate("() => document.getElementById('startRunBtn').click()")
    print("Clicked run, waiting for completion...")

    for i in range(60):
        time.sleep(3)
        btn = page.evaluate("() => document.getElementById('startRunBtn').textContent.trim()")
        print(f"  t={3*(i+1)}s btn={repr(btn)}")
        # Stop when button no longer says Stop
        if 'Stop' not in btn:
            print("  -> Run finished!")
            break

    time.sleep(1)

    # Now dump all elements that could have scores
    results = page.evaluate("""() => {
        const out = {};
        // Try various selectors
        out['rr-val'] = Array.from(document.querySelectorAll('.rr-val')).map(e => ({
            tag: e.tagName, class: e.className, text: e.textContent.trim()
        }));
        out['result-summary'] = Array.from(document.querySelectorAll('.result-summary')).map(e => ({
            tag: e.tagName, class: e.className, text: e.textContent.trim().substring(0, 100)
        }));
        // Search for score-like numbers in spans/divs
        out['spans_with_numbers'] = Array.from(document.querySelectorAll('span, div')).filter(e => {
            const t = e.textContent.trim();
            return /^\\d{3,4}$/.test(t) && e.children.length === 0;
        }).map(e => ({tag: e.tagName, class: e.className, id: e.id, text: e.textContent.trim()})).slice(0, 20);
        // Look for any element containing 'score' or 'acc' or 'smooth' in class/id
        out['score_elements'] = Array.from(document.querySelectorAll('[class*="score"],[id*="score"],[class*="acc"],[id*="acc"],[class*="result"],[id*="result"]')).map(e => ({
            tag: e.tagName, class: e.className, id: e.id, text: e.textContent.trim().substring(0, 80)
        })).slice(0, 20);
        // Check button text again
        out['btn_text'] = (document.getElementById('startRunBtn') || {textContent: 'NOT FOUND'}).textContent.trim();
        out['btn_charcode'] = [...((document.getElementById('startRunBtn') || {textContent: ''}).textContent)].map(c => c.charCodeAt(0));
        return out;
    }""")
    
    print("\n=== DOM Analysis ===")
    for k, v in results.items():
        print(f"\n{k}:")
        print(json.dumps(v, ensure_ascii=False, indent=2)[:500])

    browser.close()
    print("\nDOM DIAGNOSTIC COMPLETE")
