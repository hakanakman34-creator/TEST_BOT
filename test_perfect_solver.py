import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def test_chapter1():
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

        # 1. Exercise 1 & 2
        page.goto("https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", wait_until="domcontentloaded")
        time.sleep(3)

        # Exercise 1: Click '6'
        print("Solving Exercise 1...")
        sec1 = page.locator('section[id="1"]').first
        sec1.scroll_into_view_if_needed()
        time.sleep(1)
        sec1.locator("div:has-text('6')").last.click()
        time.sleep(1)
        sec1.locator("div:has-text('Submit answer')").last.click()
        time.sleep(3)
        print("Ex 1 result:", [l.strip() for l in sec1.inner_text().split('\n') if 'correct' in l.lower()])

        # Exercise 2: Click 'PAN-NYC-CAS-AMS-HEL' or lowest emission
        print("Solving Exercise 2...")
        sec2 = page.locator('section[id="2"]').first
        sec2.scroll_into_view_if_needed()
        time.sleep(1)
        # Select first option in Exercise 2
        opts2 = sec2.locator(".css-wuocdz > div, .css-ysulxw, div[class*='css-']").all()
        for o in opts2:
            txt = o.inner_text().strip()
            if "PAN" in txt:
                print("Clicking Ex 2 option:", txt)
                o.click()
                break
        time.sleep(1)
        sec2.locator("div:has-text('Submit answer')").last.click()
        time.sleep(3)
        print("Ex 2 result:", [l.strip() for l in sec2.inner_text().split('\n') if 'correct' in l.lower()])

        # 2. Hill climbing page
        page.goto("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", wait_until="domcontentloaded")
        time.sleep(3)

        # Exercise 4: Probabilities (0.14)
        print("Solving Exercise 4...")
        sec4 = page.locator('section[id="4"]').first
        sec4.scroll_into_view_if_needed()
        time.sleep(1)
        sec4.locator("div:has-text('0.14'), label:has-text('0.14')").last.click()
        time.sleep(1)
        sec4.locator("div:has-text('Submit answer')").last.click()
        time.sleep(3)
        print("Ex 4 result:", [l.strip() for l in sec4.inner_text().split('\n') if 'correct' in l.lower()])

        # Exercise 5: Warm-up temperature (True)
        print("Solving Exercise 5...")
        sec5 = page.locator('section[id="5"]').first
        sec5.scroll_into_view_if_needed()
        time.sleep(1)
        sec5.locator("div:has-text('True'), label:has-text('True')").last.click()
        time.sleep(1)
        sec5.locator("div:has-text('Submit answer')").last.click()
        time.sleep(3)
        print("Ex 5 result:", [l.strip() for l in sec5.inner_text().split('\n') if 'correct' in l.lower()])

        # Exercise 6: Simulated Annealing (0.90)
        print("Solving Exercise 6...")
        sec6 = page.locator('section[id="6"]').first
        sec6.scroll_into_view_if_needed()
        time.sleep(1)
        sec6.locator("div:has-text('0.90'), label:has-text('0.90')").last.click()
        time.sleep(1)
        sec6.locator("div:has-text('Submit answer')").last.click()
        time.sleep(3)
        print("Ex 6 result:", [l.strip() for l in sec6.inner_text().split('\n') if 'correct' in l.lower()])

        browser.close()

if __name__ == "__main__":
    test_chapter1()
