import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def solve_remaining():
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

        # 1. Chapter 2: Probability Fundamentals (Exercise 7)
        print("\n--- Exercise 7 ---")
        page.goto("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", wait_until="domcontentloaded")
        time.sleep(3)
        sec7 = page.locator('section[id="7"]').first
        sec7.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        sec7.locator("div:has-text('100'), label:has-text('100')").last.click(force=True)
        time.sleep(1)
        sec7.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)

        # 2. Chapter 2: Bayes Rule (Exercise 9)
        print("\n--- Exercise 9 ---")
        page.goto("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/the-bayes-rule", wait_until="domcontentloaded")
        time.sleep(3)
        sec9 = page.locator('section[id="9"]').first
        sec9.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        # Select choices in Exercise 9 (80%, 64%, etc.)
        opts9 = sec9.locator(".css-ysulxw, div[class*='e1li3m6d7'], label").all()
        for o in opts9:
            t = o.inner_text().strip()
            if "0.64" in t or "64%" in t or "64" in t:
                o.click(force=True)
                break
        time.sleep(1)
        sec9.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)

        # 3. Chapter 2: Naive Bayes (Exercise 10)
        print("\n--- Exercise 10 ---")
        page.goto("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/naive-bayes-classifier", wait_until="domcontentloaded")
        time.sleep(3)
        sec10 = page.locator('section[id="10"]').first
        sec10.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        opts10 = sec10.locator(".css-ysulxw, div[class*='e1li3m6d7'], label").all()
        for o in opts10:
            t = o.inner_text().strip()
            if "6/11" in t or "6:5" in t or "6 to 5" in t:
                o.click(force=True)
                break
        time.sleep(1)
        sec10.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)

        # 4. Chapter 3: Linear regression (Exercises 11, 12, 13, 14)
        print("\n--- Exercises 11, 12, 13, 14 ---")
        page.goto("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", wait_until="domcontentloaded")
        time.sleep(3)
        for ex_id, target in [(11, "245000"), (12, "1.0"), (13, "107950"), (14, "larger")]:
            sec = page.locator(f'section[id="{ex_id}"]').first
            sec.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
            time.sleep(1)
            opts = sec.locator(".css-ysulxw, div[class*='e1li3m6d7'], label").all()
            for o in opts:
                if target in o.inner_text().strip():
                    o.click(force=True)
                    break
            time.sleep(1)
            sec.locator("div:has-text('Submit answer')").last.click(force=True)
            time.sleep(3)

        # 5. Chapter 3: Nearest Neighbor (Exercise 15, 16)
        print("\n--- Exercises 15, 16 ---")
        page.goto("https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", wait_until="domcontentloaded")
        time.sleep(3)
        # Ex 15
        sec15 = page.locator('section[id="15"]').first
        sec15.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        for o in sec15.locator(".css-ysulxw, div[class*='e1li3m6d7'], label").all():
            if "8" in o.inner_text().strip():
                o.click(force=True)
                break
        time.sleep(1)
        sec15.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)
        # Ex 16
        sec16 = page.locator('section[id="16"]').first
        sec16.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        for o in sec16.locator(".css-ysulxw, div[class*='e1li3m6d7'], label").all():
            if "cabin" in o.inner_text().strip().lower():
                o.click(force=True)
                break
        time.sleep(1)
        sec16.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)

        # 6. Chapter 3: Working with Text (Exercise 17, 18)
        print("\n--- Exercises 17, 18 ---")
        page.goto("https://buildingai.elementsofai.com/Machine-Learning/working-with-text", wait_until="domcontentloaded")
        time.sleep(3)
        # Ex 17
        sec17 = page.locator('section[id="17"]').first
        sec17.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        for o in sec17.locator(".css-ysulxw, div[class*='e1li3m6d7'], label").all():
            if "3" in o.inner_text().strip():
                o.click(force=True)
                break
        time.sleep(1)
        sec17.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)
        # Ex 18
        sec18 = page.locator('section[id="18"]').first
        sec18.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        for o in sec18.locator(".css-ysulxw, div[class*='e1li3m6d7'], label").all():
            if "0.15" in o.inner_text().strip() or "15" in o.inner_text().strip():
                o.click(force=True)
                break
        time.sleep(1)
        sec18.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)

        # 7. Chapter 3: Overfitting (Exercise 19)
        print("\n--- Exercise 19 ---")
        page.goto("https://buildingai.elementsofai.com/Machine-Learning/overfitting", wait_until="domcontentloaded")
        time.sleep(3)
        sec19 = page.locator('section[id="19"]').first
        sec19.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        for o in sec19.locator(".css-ysulxw, div[class*='e1li3m6d7'], label").all():
            if "k = 1" in o.inner_text().strip() or "1" in o.inner_text().strip():
                o.click(force=True)
                break
        time.sleep(1)
        sec19.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)

        # 8. Chapter 4: Neural networks (Exercise 21)
        print("\n--- Exercise 21 ---")
        page.goto("https://buildingai.elementsofai.com/Neural-Networks/from-logistic-regression-to-neural-networks", wait_until="domcontentloaded")
        time.sleep(3)
        sec21 = page.locator('section[id="21"]').first
        sec21.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        for o in sec21.locator(".css-ysulxw, div[class*='e1li3m6d7'], label").all():
            if "relu" in o.inner_text().strip().lower():
                o.click(force=True)
                break
        time.sleep(1)
        sec21.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)

        # Final Dashboard
        print("\n--- Checking Final Progress ---")
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(5)
        stats = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('*'))
                .filter(el => el.innerText && el.innerText.length > 0 && el.innerText.length < 50 && el.children.length === 0)
                .map(el => el.innerText.trim());
        }""")
        for idx, item in enumerate(stats[:30]):
            print(f"[{idx}] {item}")

        browser.close()

if __name__ == "__main__":
    solve_remaining()
