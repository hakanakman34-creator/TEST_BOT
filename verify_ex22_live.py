import sys
import os
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def check_ex22():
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

        print("[NAVIGATE] Opening Exercise 22: Your AI Idea...")
        page.goto("https://buildingai.elementsofai.com/Conclusion/your-ai-idea", wait_until="domcontentloaded")
        time.sleep(3)

        # Inspect Exercise 22 container
        sec22 = page.locator("section[id='22'], div:has(h2:has-text('Exercise 22'))").first
        
        inputs = page.locator("input[placeholder*='Github Repo URL'], input[type='text']").all()
        input_values = [inp.input_value() for inp in inputs]
        
        # Check text in the section
        text_content = sec22.inner_text() if sec22.is_visible() else page.locator("main").inner_text()
        
        # Take screenshot
        os.makedirs("data/logs", exist_ok=True)
        screenshot_path = "data/logs/ex22_live_verification.png"
        page.screenshot(path=screenshot_path, full_page=True)
        
        print("\n==========================================")
        print("EXERCISE 22 LIVE DOM STATE:")
        print("==========================================")
        print(f"Input Field Count: {len(inputs)}")
        for idx, val in enumerate(input_values):
            print(f"  Input [{idx}] Current Value: '{val}'")
        
        print("\nPage Content Snippet for Exercise 22:")
        for line in text_content.split("\n"):
            if any(k in line.lower() for k in ["exercise 22", "github", "submitted", "answer", "url", "points", "correct"]):
                print("  ->", line.strip())

        browser.close()

if __name__ == "__main__":
    check_ex22()
