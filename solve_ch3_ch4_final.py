import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def solve_final():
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
        # 1. Linear regression (11, 12, 13, 14)
        # ----------------------------------------------------
        print("\n--- Linear Regression (11-14) ---")
        page.goto("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", wait_until="domcontentloaded")
        time.sleep(3)
        targets = {
            11: ["245000", "245 000"],
            12: ["1.0", "1.0, 2.0", "2.0"],
            13: ["107950", "107 950"],
            14: ["larger", "greater", "The test error"]
        }
        for ex_id, kws in targets.items():
            try:
                sec = page.locator(f'section[id="{ex_id}"]').first
                if not sec.is_visible():
                    continue
                txt = sec.inner_text()
                if "Your answer is correct" in txt or "Points awarded" in txt or "Try intermediate" in txt:
                    print(f"Exercise {ex_id} already has points. Skipping.")
                    continue
                beg = sec.locator("div[class*='e1ourti63']:has-text('Beginner')").first
                if beg.is_visible():
                    beg.click(force=True)
                    time.sleep(1)
                for g in sec.locator(".css-wuocdz").all():
                    for o in g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all():
                        if any(kw.lower() in o.inner_text().lower() for kw in kws):
                            o.click(force=True)
                            time.sleep(0.5)
                            break
                sub = sec.locator("div:has-text('Submit answer')").last
                if sub.is_visible():
                    sub.click(force=True)
                    time.sleep(3)
                print(f"Exercise {ex_id} submitted.")
            except Exception as e:
                print(f"Note on {ex_id}: {e}")

        # ----------------------------------------------------
        # 2. Nearest Neighbor (15, 16)
        # ----------------------------------------------------
        print("\n--- Nearest Neighbor (15, 16) ---")
        page.goto("https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", wait_until="domcontentloaded")
        time.sleep(3)
        for ex_id, kws in [(15, ["8", "7", "9", "3"]), (16, ["cabin"])]:
            try:
                sec = page.locator(f'section[id="{ex_id}"]').first
                if not sec.is_visible():
                    continue
                txt = sec.inner_text()
                if "Your answer is correct" in txt or "Points awarded" in txt or "Try intermediate" in txt:
                    print(f"Exercise {ex_id} already has points. Skipping.")
                    continue
                beg = sec.locator("div[class*='e1ourti63']:has-text('Beginner')").first
                if beg.is_visible():
                    beg.click(force=True)
                    time.sleep(1)
                for g in sec.locator(".css-wuocdz").all():
                    for o in g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all():
                        if any(kw.lower() in o.inner_text().lower() for kw in kws):
                            o.click(force=True)
                            time.sleep(0.5)
                            break
                sub = sec.locator("div:has-text('Submit answer')").last
                if sub.is_visible():
                    sub.click(force=True)
                    time.sleep(3)
                print(f"Exercise {ex_id} submitted.")
            except Exception as e:
                print(f"Note on {ex_id}: {e}")

        # ----------------------------------------------------
        # 3. Working with Text (17, 18)
        # ----------------------------------------------------
        print("\n--- Working with Text (17, 18) ---")
        page.goto("https://buildingai.elementsofai.com/Machine-Learning/working-with-text", wait_until="domcontentloaded")
        time.sleep(3)
        for ex_id, kws in [(17, ["3", "1st and the 3rd"]), (18, ["0.15", "15", "0.2"])]:
            try:
                sec = page.locator(f'section[id="{ex_id}"]').first
                if not sec.is_visible():
                    continue
                txt = sec.inner_text()
                if "Your answer is correct" in txt or "Points awarded" in txt or "Try intermediate" in txt:
                    print(f"Exercise {ex_id} already has points. Skipping.")
                    continue
                beg = sec.locator("div[class*='e1ourti63']:has-text('Beginner')").first
                if beg.is_visible():
                    beg.click(force=True)
                    time.sleep(1)
                for g in sec.locator(".css-wuocdz").all():
                    for o in g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all():
                        if any(kw.lower() in o.inner_text().lower() for kw in kws):
                            o.click(force=True)
                            time.sleep(0.5)
                            break
                sub = sec.locator("div:has-text('Submit answer')").last
                if sub.is_visible():
                    sub.click(force=True)
                    time.sleep(3)
                print(f"Exercise {ex_id} submitted.")
            except Exception as e:
                print(f"Note on {ex_id}: {e}")

        # ----------------------------------------------------
        # 4. Overfitting (19)
        # ----------------------------------------------------
        print("\n--- Overfitting (19) ---")
        page.goto("https://buildingai.elementsofai.com/Machine-Learning/overfitting", wait_until="domcontentloaded")
        time.sleep(3)
        try:
            sec19 = page.locator('section[id="19"]').first
            txt = sec19.inner_text()
            if not ("Your answer is correct" in txt or "Points awarded" in txt or "Try intermediate" in txt):
                beg = sec19.locator("div[class*='e1ourti63']:has-text('Beginner')").first
                if beg.is_visible():
                    beg.click(force=True)
                    time.sleep(1)
                for g in sec19.locator(".css-wuocdz").all():
                    for o in g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all():
                        if any(kw in o.inner_text() for kw in ["k = 1", "1"]):
                            o.click(force=True)
                            time.sleep(0.5)
                            break
                sub = sec19.locator("div:has-text('Submit answer')").last
                if sub.is_visible():
                    sub.click(force=True)
                    time.sleep(3)
            print("Exercise 19 processed.")
        except Exception as e:
            print(f"Note on 19: {e}")

        # ----------------------------------------------------
        # 5. Neural Networks (21)
        # ----------------------------------------------------
        print("\n--- Neural Networks (21) ---")
        page.goto("https://buildingai.elementsofai.com/Neural-Networks/from-logistic-regression-to-neural-networks", wait_until="domcontentloaded")
        time.sleep(3)
        try:
            sec21 = page.locator('section[id="21"]').first
            txt = sec21.inner_text()
            if not ("Your answer is correct" in txt or "Points awarded" in txt or "Try intermediate" in txt):
                beg = sec21.locator("div[class*='e1ourti63']:has-text('Beginner')").first
                if beg.is_visible():
                    beg.click(force=True)
                    time.sleep(1)
                for g in sec21.locator(".css-wuocdz").all():
                    for o in g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all():
                        if "relu" in o.inner_text().lower():
                            o.click(force=True)
                            time.sleep(0.5)
                            break
                sub = sec21.locator("div:has-text('Submit answer')").last
                if sub.is_visible():
                    sub.click(force=True)
                    time.sleep(3)
            print("Exercise 21 processed.")
        except Exception as e:
            print(f"Note on 21: {e}")

        # ----------------------------------------------------
        # 6. Final Dashboard Check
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
    solve_final()
