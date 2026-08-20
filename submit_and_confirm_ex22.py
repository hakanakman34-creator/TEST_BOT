import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def submit_and_confirm_ex22(repo_url="https://github.com/hakanakman34-creator/TEST_BOT"):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        print("[LOGIN] Logging in as Hakan Akman...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        print("[NAVIGATE] Opening Exercise 22...")
        page.goto("https://buildingai.elementsofai.com/Conclusion/your-ai-idea", wait_until="domcontentloaded")
        time.sleep(3)

        # Inspect input & container
        input_box = page.locator("input[placeholder*='Github Repo URL'], input[type='text']").first
        input_box.scroll_into_view_if_needed()
        time.sleep(1)

        print("Filling URL:", repo_url)
        input_box.click()
        input_box.fill(repo_url)
        time.sleep(1)
        page.keyboard.press("Tab")
        time.sleep(1)

        # Inspect all buttons or clickable divs near input
        buttons = page.locator("button, div[class*='css-']").all()
        for b in buttons:
            txt = b.inner_text().strip().lower()
            if any(k in txt for k in ["submit", "send", "save"]):
                print("Found button/div:", txt)
                if "submit" in txt and len(txt) < 30:
                    b.click(force=True)
                    print("Clicked:", txt)
                    time.sleep(3)
                    break

        time.sleep(3)
        # Check input value again
        val = input_box.input_value()
        print("Value in input after submit:", val)

        page.screenshot(path="data/logs/ex22_after_submit.png", full_page=True)
        browser.close()

if __name__ == "__main__":
    submit_and_confirm_ex22()
