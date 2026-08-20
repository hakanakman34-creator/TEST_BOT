from playwright.sync_api import sync_playwright
import time

def check_dashboard():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        print("Logging in to check dashboard...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        # Check progress text
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(3)

        body_text = page.inner_text("body")
        for line in body_text.split('\n'):
            if any(k in line.lower() for k in ['progress', 'exercises', 'correct', 'beginner', 'intermediate', 'advanced', '%']):
                print("PROGRESS LINE:", line.strip())

        browser.close()

if __name__ == "__main__":
    check_dashboard()
