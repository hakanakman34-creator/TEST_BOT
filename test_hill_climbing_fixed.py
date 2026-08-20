from playwright.sync_api import sync_playwright
import time

EX3 = """import math, random

def main(h):
    # coordinate x goes from 0 to 99
    x0 = random.randint(1, 98)
    x = x0

    while True:
        if x > 0 and h[x - 1] > h[x]:
            x = x - 1
        elif x < 99 and h[x + 1] > h[x]:
            x = x + 1
        else:
            break

    return x0, x"""

EX4 = """import random

def main():
    prob = 0.80
    if random.random() < prob:
        favourite = "dogs"
    else:
        favourite = "cats"
    print("I love " + favourite)

main()"""

EX6 = """import math, random
import numpy as np

def main(h, x):
    n = len(h)
    steps = 1000
    for step in range(steps):
        T = 2 * max(0, ((steps - step*1.2)/steps))**3
        x_new = random.randint(max(0, x - 2), min(n - 1, x + 2))
        S_old = h[x]
        S_new = h[x_new]
        if S_new > S_old:
            x = x_new
        elif T > 0:
            prob = math.exp((S_new - S_old) / T)
            if random.random() < prob:
                x = x_new
    return x"""

def test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(permissions=["clipboard-read", "clipboard-write"])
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

        tests = [(3, EX3), (4, EX4), (6, EX6)]
        for ex_id, code in tests:
            print(f"\n--- Testing Exercise {ex_id} ---")
            sec = page.locator(f'section[id="{ex_id}"]').first
            sec.scroll_into_view_if_needed()
            time.sleep(1)

            sec.locator("div:has-text('Intermediate')").first.click()
            time.sleep(2)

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

            print(f"Clicking Test for Exercise {ex_id}...")
            test_btn = sec.locator("div:has-text('Test')").last
            test_btn.click()

            for _ in range(12):
                time.sleep(1)
                txt = sec.inner_text()
                if "Submitting Exercise" in txt or "Test Passed" in txt or "Points awarded" in txt:
                    print(f"✅ EXERCISE {ex_id} PASSED AND SUBMITTED!")
                    break
                elif "Test Failed" in txt or "Error" in txt:
                    print(f"❌ Exercise {ex_id} test result:\n", txt[-300:])
                    break

        browser.close()

if __name__ == "__main__":
    test()
