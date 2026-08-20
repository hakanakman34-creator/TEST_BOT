import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def solve_everything():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        print("[LOGIN] Authenticating as Hakan Akman...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        # ----------------------------------------------------
        # 1. Chapter 2: Exercise 7 (Flip the coin)
        # ----------------------------------------------------
        print("\n--- Exercise 7 ---")
        page.goto("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", wait_until="domcontentloaded")
        time.sleep(3)
        sec7 = page.locator('section[id="7"]').first
        sec7.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        # Select 0.25 (in first group) and 0.0625 (in second group)
        sec7.locator(".css-wuocdz").nth(0).locator("div:has-text('0.25')").last.click(force=True)
        time.sleep(0.5)
        sec7.locator(".css-wuocdz").nth(1).locator("div:has-text('0.0625')").last.click(force=True)
        time.sleep(0.5)
        sec7.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)
        print("Exercise 7 submitted.")

        # ----------------------------------------------------
        # 2. Chapter 2: Exercise 9 (The Bayes Rule)
        # ----------------------------------------------------
        print("\n--- Exercise 9 ---")
        page.goto("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/the-bayes-rule", wait_until="domcontentloaded")
        time.sleep(3)
        sec9 = page.locator('section[id="9"]').first
        sec9.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        # Click all choices in sec9
        groups9 = sec9.locator(".css-wuocdz").all()
        for g in groups9:
            opts = g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all()
            for o in opts:
                if any(k in o.inner_text() for k in ["64", "0.64", "80", "10", "4"]):
                    o.click(force=True)
                    time.sleep(0.5)
                    break
        sec9.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)
        print("Exercise 9 submitted.")

        # ----------------------------------------------------
        # 3. Chapter 2: Exercise 10 (Naive Bayes classifier)
        # ----------------------------------------------------
        print("\n--- Exercise 10 ---")
        page.goto("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/naive-bayes-classifier", wait_until="domcontentloaded")
        time.sleep(3)
        sec10 = page.locator('section[id="10"]').first
        sec10.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        for g in sec10.locator(".css-wuocdz").all():
            for o in g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all():
                if any(k in o.inner_text() for k in ["6/11", "6:5", "6 to 5", "loaded", "loaded die", "0.5"]):
                    o.click(force=True)
                    time.sleep(0.5)
                    break
        sec10.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)
        print("Exercise 10 submitted.")

        # ----------------------------------------------------
        # 4. Chapter 3: Exercises 11, 12, 13, 14 (Linear regression)
        # ----------------------------------------------------
        print("\n--- Exercises 11, 12, 13, 14 ---")
        page.goto("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", wait_until="domcontentloaded")
        time.sleep(3)
        targets = {
            11: ["245000", "245 000"],
            12: ["1.0", "1.0, 2.0", "2.0"],
            13: ["107950", "107 950"],
            14: ["larger", "greater", "The test error"]
        }
        for ex_id, kws in targets.items():
            sec = page.locator(f'section[id="{ex_id}"]').first
            sec.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
            time.sleep(1)
            for g in sec.locator(".css-wuocdz").all():
                for o in g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all():
                    if any(kw.lower() in o.inner_text().lower() for kw in kws):
                        o.click(force=True)
                        time.sleep(0.5)
                        break
            sec.locator("div:has-text('Submit answer')").last.click(force=True)
            time.sleep(3)
            print(f"Exercise {ex_id} submitted.")

        # ----------------------------------------------------
        # 5. Chapter 3: Exercises 15, 16 (Nearest Neighbor)
        # ----------------------------------------------------
        print("\n--- Exercises 15, 16 ---")
        page.goto("https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", wait_until="domcontentloaded")
        time.sleep(3)
        # Ex 15
        sec15 = page.locator('section[id="15"]').first
        sec15.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        for g in sec15.locator(".css-wuocdz").all():
            for o in g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all():
                if any(kw in o.inner_text() for kw in ["8", "7", "9", "3"]):
                    o.click(force=True)
                    time.sleep(0.5)
                    break
        sec15.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)
        # Ex 16
        sec16 = page.locator('section[id="16"]').first
        sec16.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        for g in sec16.locator(".css-wuocdz").all():
            for o in g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all():
                if "cabin" in o.inner_text().lower():
                    o.click(force=True)
                    time.sleep(0.5)
                    break
        sec16.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)
        print("Exercises 15 & 16 submitted.")

        # ----------------------------------------------------
        # 6. Chapter 3: Exercises 17, 18 (Working with Text)
        # ----------------------------------------------------
        print("\n--- Exercises 17, 18 ---")
        page.goto("https://buildingai.elementsofai.com/Machine-Learning/working-with-text", wait_until="domcontentloaded")
        time.sleep(3)
        # Ex 17
        sec17 = page.locator('section[id="17"]').first
        sec17.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        for g in sec17.locator(".css-wuocdz").all():
            for o in g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all():
                if "3" in o.inner_text() or "1st and the 3rd" in o.inner_text():
                    o.click(force=True)
                    time.sleep(0.5)
                    break
        sec17.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)
        # Ex 18
        sec18 = page.locator('section[id="18"]').first
        sec18.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        for g in sec18.locator(".css-wuocdz").all():
            for o in g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all():
                if any(kw in o.inner_text() for kw in ["0.15", "15", "0.2"]):
                    o.click(force=True)
                    time.sleep(0.5)
                    break
        sec18.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)
        print("Exercises 17 & 18 submitted.")

        # ----------------------------------------------------
        # 7. Chapter 3: Exercise 19 (Overfitting)
        # ----------------------------------------------------
        print("\n--- Exercise 19 ---")
        page.goto("https://buildingai.elementsofai.com/Machine-Learning/overfitting", wait_until="domcontentloaded")
        time.sleep(3)
        sec19 = page.locator('section[id="19"]').first
        sec19.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        for g in sec19.locator(".css-wuocdz").all():
            for o in g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all():
                if "k = 1" in o.inner_text() or "1" in o.inner_text():
                    o.click(force=True)
                    time.sleep(0.5)
                    break
        sec19.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)
        print("Exercise 19 submitted.")

        # ----------------------------------------------------
        # 8. Chapter 4: Exercise 21 (Neural Networks)
        # ----------------------------------------------------
        print("\n--- Exercise 21 ---")
        page.goto("https://buildingai.elementsofai.com/Neural-Networks/from-logistic-regression-to-neural-networks", wait_until="domcontentloaded")
        time.sleep(3)
        sec21 = page.locator('section[id="21"]').first
        sec21.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(1)
        for g in sec21.locator(".css-wuocdz").all():
            for o in g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all():
                if "relu" in o.inner_text().lower():
                    o.click(force=True)
                    time.sleep(0.5)
                    break
        sec21.locator("div:has-text('Submit answer')").last.click(force=True)
        time.sleep(3)
        print("Exercise 21 submitted.")

        # ----------------------------------------------------
        # 9. Read Final Course Progress
        # ----------------------------------------------------
        print("\n==========================================")
        print("READING FINAL COURSE PROGRESS ON DASHBOARD...")
        print("==========================================")
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(5)

        stats = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('*'))
                .filter(el => el.innerText && el.innerText.length > 0 && el.innerText.length < 50 && el.children.length === 0)
                .map(el => el.innerText.trim());
        }""")
        
        print("\n--- FINAL DASHBOARD STATUS ---")
        for idx, item in enumerate(stats[:30]):
            print(f"[{idx}] {item}")

        browser.close()

if __name__ == "__main__":
    solve_everything()
