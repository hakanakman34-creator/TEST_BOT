from playwright.sync_api import sync_playwright
import time

def test_ex1_click():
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
        print("Clicking option '6' in Exercise 1...")
        # Find exact option with text 6
        sec1.locator(".css-wuocdz > div:has-text('6'), div:has-text('6')").last.click()
        time.sleep(1)

        print("Clicking Submit answer...")
        sec1.locator("div:has-text('Submit answer')").last.click()
        time.sleep(4)

        page.screenshot(path="./data/logs/ex1_after_option_click.png")

        # Check section text
        print("Exercise 1 text after submit:\n", sec1.inner_text())

        browser.close()

if __name__ == "__main__":
    test_ex1_click()
