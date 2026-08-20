from playwright.sync_api import sync_playwright
import time
from pathlib import Path

def test_do_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        print("Navigating to /signin ...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="networkidle")
        time.sleep(2)

        # Fill first input (email)
        inputs = page.locator("input").all()
        if len(inputs) >= 2:
            print("Filling email...")
            inputs[0].fill("hakanakman34@gmail.com")
            print("Filling password...")
            inputs[1].fill("43Ataece34*")

            # Click Sign in button
            print("Clicking Sign in button...")
            page.locator("button:has-text('Sign in')").first.click()
            time.sleep(4)
            page.wait_for_load_state("networkidle")
            
            page.screenshot(path="./data/logs/after_login.png")
            print("Current URL after login:", page.url)
            
            # Save storage state
            Path("./data/state").mkdir(parents=True, exist_ok=True)
            context.storage_state(path="./data/state/auth_state.json")
            print("Session state saved successfully to ./data/state/auth_state.json")

        browser.close()

if __name__ == "__main__":
    test_do_login()
