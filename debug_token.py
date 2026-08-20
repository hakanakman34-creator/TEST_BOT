from playwright.sync_api import sync_playwright
import time
import json

def get_auth_tokens():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        print("Logging in to inspect localStorage...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        # Get localStorage
        ls = page.evaluate("() => Object.assign({}, window.localStorage)")
        print("ALL LOCAL STORAGE KEYS:", list(ls.keys()))
        for k, v in ls.items():
            print(f"\n--- KEY: {k} ---")
            print(v[:500])

        browser.close()

if __name__ == "__main__":
    get_auth_tokens()
