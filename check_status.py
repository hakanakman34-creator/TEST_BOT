from playwright.sync_api import sync_playwright
import time

def check_ex1():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Login
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        # Optimization page
        page.goto("https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", wait_until="domcontentloaded")
        time.sleep(3)

        sec1 = page.locator('section[id="1"]').first
        print("EXERCISE 1 TEXT:\n", sec1.inner_text())

        # Check section exercise header on top of the page
        status_box = page.locator(".css-rl811z, .css-1b2xcrz").all()
        for sb in status_box:
            print("STATUS BOX:\n", sb.inner_text())

        browser.close()

if __name__ == "__main__":
    check_ex1()
