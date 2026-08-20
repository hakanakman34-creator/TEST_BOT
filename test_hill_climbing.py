from playwright.sync_api import sync_playwright
import time
from auto_solve_all import SOLUTIONS

def test_hill_climbing():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(permissions=["clipboard-read", "clipboard-write"], viewport={"width": 1400, "height": 900})
        page = context.new_page()

        # Login
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        # Hill climbing
        page.goto("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", wait_until="domcontentloaded")
        time.sleep(3)

        for ex_id in [3, 4, 6]:
            print(f"\n--- Solving Exercise {ex_id} ---")
            sec = page.locator(f'section[id="{ex_id}"]').first
            sec.scroll_into_view_if_needed()
            time.sleep(1)

            # Click Intermediate
            sec.locator("div:has-text('Intermediate')").first.click()
            time.sleep(2)

            code = SOLUTIONS[ex_id]
            # Click exactly inside this section's Monaco editor
            monaco_editor = sec.locator(".monaco-editor").first
            lines = monaco_editor.locator(".view-lines, textarea").first
            lines.click()
            time.sleep(0.5)

            page.keyboard.press("Control+A")
            time.sleep(0.2)
            page.evaluate("(c) => navigator.clipboard.writeText(c)", code)
            time.sleep(0.2)
            page.keyboard.press("Control+V")
            time.sleep(1)

            print("Clicking Test button...")
            test_btn = sec.locator("div:has-text('Test')").last
            test_btn.click()
            
            # Wait for test completion
            print("Waiting for test execution...")
            for _ in range(12):
                time.sleep(1)
                txt = sec.inner_text()
                if "Submitting Exercise" in txt or "Test Passed" in txt or "Points awarded" in txt:
                    print(f"Exercise {ex_id} passed!")
                    break
                elif "Test Failed" in txt or "Error" in txt:
                    print(f"Exercise {ex_id} test result:\n", txt[-300:])
                    break

        browser.close()

if __name__ == "__main__":
    test_hill_climbing()
