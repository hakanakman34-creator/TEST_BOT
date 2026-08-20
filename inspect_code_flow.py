from playwright.sync_api import sync_playwright
import time
from src.solver.code_solver import CANONICAL_SOLUTIONS

def inspect_code_exercise():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        # Listen to all network POST requests
        page.on("request", lambda req: print(f"API REQ: {req.method} {req.url}") if "api" in req.url or "progress" in req.url else None)
        page.on("response", lambda res: print(f"API RES: {res.status} {res.url}") if "api" in res.url or "progress" in res.url else None)

        # Login
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        # Optimization
        page.goto("https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", wait_until="domcontentloaded")
        time.sleep(3)

        sec1 = page.locator('section[id="1"]').first
        sec1.scroll_into_view_if_needed()
        time.sleep(1)

        print("Clicking Intermediate in Exercise 1...")
        sec1.locator("div:has-text('Intermediate')").first.click()
        time.sleep(3)

        # Print all buttons in sec1 after clicking Intermediate
        btns = page.evaluate("""() => {
            const s = document.querySelector('section[id="1"]');
            return Array.from(s.querySelectorAll('*')).map(el => ({
                tag: el.tagName,
                text: el.innerText.trim(),
                className: el.className
            })).filter(x => x.text.length > 0 && x.text.length < 30);
        }""")
        print("Buttons/clickable in Intermediate:")
        for b in btns:
            print("  ", b)

        # Set code
        code = CANONICAL_SOLUTIONS[1]["intermediate"]
        page.evaluate("""(code) => {
            if (window.monaco && window.monaco.editor) {
                const eds = window.monaco.editor.getEditors();
                if (eds && eds.length > 0) {
                    eds[eds.length - 1].setValue(code);
                }
            }
        }""", code)
        time.sleep(2)

        # Click Test / Run / Submit
        action_btn = sec1.locator("div:has-text('Submit answer'), div:has-text('Test answer'), div:has-text('Run code')").last
        if action_btn.is_visible():
            print("Clicking action button:", action_btn.inner_text())
            action_btn.click()
            print("Waiting for Pyodide execution...")
            time.sleep(8)

        # Print state after execution
        print("Exercise 1 inner text after execution:\n", sec1.inner_text()[-400:])

        browser.close()

if __name__ == "__main__":
    inspect_code_exercise()
