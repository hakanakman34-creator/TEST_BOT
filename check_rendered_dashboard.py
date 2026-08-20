from playwright.sync_api import sync_playwright
import time

def check_rendered_dashboard():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        # Login
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        # Wait for dashboard to fetch progress from mooc.fi
        print("Waiting for dashboard API sync...")
        time.sleep(5)
        
        # Take full page screenshot
        page.screenshot(path="./data/logs/live_rendered_dashboard.png", full_page=True)

        # Extract all progress blocks from the DOM
        body_text = page.inner_text("body")
        print("\n--- RENDERED DASHBOARD TEXT ---")
        for line in body_text.split('\n'):
            line_str = line.strip()
            if line_str and any(k in line_str.lower() for k in ['greetings', 'correct answers', 'exercises completed', 'beginner', 'intermediate', 'advanced', '%', 'chapter 1', 'chapter 2', 'chapter 3', 'chapter 4', 'chapter 5']):
                print("  ", line_str)

        browser.close()

if __name__ == "__main__":
    check_rendered_dashboard()
