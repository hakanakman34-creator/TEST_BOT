import sys
import time
from playwright.sync_api import sync_playwright
from src.solver.code_solver import CANONICAL_SOLUTIONS

def test_ex2():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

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

        sec2 = page.locator('section[id="2"]').first
        sec2.scroll_into_view_if_needed()
        time.sleep(1)

        # Click Intermediate
        sec2.locator("div:has-text('Intermediate')").first.click()
        time.sleep(2)

        # Set code
        code2 = CANONICAL_SOLUTIONS[2]["intermediate"]
        page.evaluate("""(code) => {
            if (window.monaco && window.monaco.editor) {
                const eds = window.monaco.editor.getEditors();
                if (eds && eds.length > 0) {
                    eds[eds.length - 1].setValue(code);
                }
            }
        }""", code2)
        time.sleep(2)

        # Click Test / Run
        test_btn = sec2.locator("div:has-text('Test'), div:has-text('Run')").first
        if test_btn.is_visible():
            print("Clicking Test button...")
            test_btn.click()

            # Wait for Submit answer button to appear
            print("Waiting for Pyodide test completion...")
            for _ in range(15):
                time.sleep(1)
                sub_btn = sec2.locator("div:has-text('Submit answer')").last
                if sub_btn.is_visible():
                    print("Submit button is now visible! Clicking Submit...")
                    sub_btn.click()
                    time.sleep(4)
                    break

        print("Exercise 2 inner text after submit:\n", sec2.inner_text())

        browser.close()

if __name__ == "__main__":
    test_ex2()
