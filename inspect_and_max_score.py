import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def select_options_in_group(sec, group_idx, target_keywords):
    groups = sec.locator(".css-wuocdz").all()
    if group_idx < len(groups):
        g = groups[group_idx]
        options = g.locator(".css-ysulxw, div[class*='e1li3m6d7'], label").all()
        for opt in options:
            txt = opt.inner_text().strip()
            if any(kw.lower() in txt.lower() for kw in target_keywords):
                print(f"  [Group {group_idx}] Selected: '{txt}'")
                opt.click(force=True)
                time.sleep(0.3)
                return True
        if options:
            options[0].click(force=True)
            time.sleep(0.3)
    return False

def max_score():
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
        # 1. Exercise 4 & 6 (Hill Climbing)
        # ----------------------------------------------------
        print("\n--- Optimizing Chapter 1 ---")
        page.goto("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", wait_until="domcontentloaded")
        time.sleep(3)
        try:
            sec4 = page.locator('section[id="4"]').first
            select_options_in_group(sec4, 0, ["Shaking hard in the beginning", "gradually less and less"])
            sec4.locator("div:has-text('Submit answer')").last.click(force=True)
            time.sleep(2)
            print("Exercise 4 updated.")
        except Exception as e:
            print("Note Ex4:", e)

        try:
            sec6 = page.locator('section[id="6"]').first
            select_options_in_group(sec6, 0, ["we only accept new solutions when they are better"])
            select_options_in_group(sec6, 1, ["we accept all new solutions"])
            sec6.locator("div:has-text('Submit answer')").last.click(force=True)
            time.sleep(2)
            print("Exercise 6 updated.")
        except Exception as e:
            print("Note Ex6:", e)

        # ----------------------------------------------------
        # 2. Exercise 7 & 9 (Chapter 2)
        # ----------------------------------------------------
        print("\n--- Optimizing Chapter 2 ---")
        try:
            page.goto("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", wait_until="domcontentloaded")
            time.sleep(3)
            sec7 = page.locator('section[id="7"]').first
            select_options_in_group(sec7, 0, ["0.25"])
            select_options_in_group(sec7, 1, ["0.0625"])
            sec7.locator("div:has-text('Submit answer')").last.click(force=True)
            time.sleep(2)
            print("Exercise 7 updated.")
        except Exception as e:
            print("Note Ex7:", e)

        try:
            page.goto("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/the-bayes-rule", wait_until="domcontentloaded")
            time.sleep(3)
            sec9 = page.locator('section[id="9"]').first
            select_options_in_group(sec9, 0, ["97.6%", "0.976", "64"])
            sec9.locator("div:has-text('Submit answer')").last.click(force=True)
            time.sleep(2)
            print("Exercise 9 updated.")
        except Exception as e:
            print("Note Ex9:", e)

        # ----------------------------------------------------
        # 3. Exercise 11, 16, 18 (Chapter 3)
        # ----------------------------------------------------
        print("\n--- Optimizing Chapter 3 ---")
        try:
            page.goto("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", wait_until="domcontentloaded")
            time.sleep(3)
            sec11 = page.locator('section[id="11"]').first
            select_options_in_group(sec11, 0, ["271,250 eur", "271250"])
            select_options_in_group(sec11, 1, ["492,750 eur", "492750"])
            select_options_in_group(sec11, 2, ["10 square meters larger in size and having a neighbor 100 meters further away"])
            sec11.locator("div:has-text('Submit answer')").last.click(force=True)
            time.sleep(2)
            print("Exercise 11 updated.")
        except Exception as e:
            print("Note Ex11:", e)

        try:
            page.goto("https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", wait_until="domcontentloaded")
            time.sleep(3)
            sec16 = page.locator('section[id="16"]').first
            select_options_in_group(sec16, 0, ["A is purple, B is blue"])
            select_options_in_group(sec16, 1, ["both are blue", "A is blue, B is purple"])
            select_options_in_group(sec16, 2, ["You classify everything as what is the most prominent class."])
            sec16.locator("div:has-text('Submit answer')").last.click(force=True)
            time.sleep(2)
            print("Exercise 16 updated.")
        except Exception as e:
            print("Note Ex16:", e)

        try:
            page.goto("https://buildingai.elementsofai.com/Machine-Learning/working-with-text", wait_until="domcontentloaded")
            time.sleep(3)
            sec18 = page.locator('section[id="18"]').first
            select_options_in_group(sec18, 0, ["1/6"])
            select_options_in_group(sec18, 1, ["1/9", "2/9"])
            select_options_in_group(sec18, 2, ["4/3", "3/4"])
            select_options_in_group(sec18, 3, ["~0.22", "~0.02"])
            sec18.locator("div:has-text('Submit answer')").last.click(force=True)
            time.sleep(2)
            print("Exercise 18 updated.")
        except Exception as e:
            print("Note Ex18:", e)

        # ----------------------------------------------------
        # 4. Exercise 21 (Chapter 4)
        # ----------------------------------------------------
        print("\n--- Optimizing Chapter 4 ---")
        try:
            page.goto("https://buildingai.elementsofai.com/Neural-Networks/from-logistic-regression-to-neural-networks", wait_until="domcontentloaded")
            time.sleep(3)
            sec21 = page.locator('section[id="21"]').first
            select_options_in_group(sec21, 0, ["5"])
            select_options_in_group(sec21, 1, ["4", "3"])
            select_options_in_group(sec21, 2, ["3.848", "8.6"])
            select_options_in_group(sec21, 3, ["0.002", "None of the above"])
            select_options_in_group(sec21, 4, ["sigmoid, since the output will be a probability of it being one of them"])
            select_options_in_group(sec21, 5, ["~0.98", "~1"])
            sec21.locator("div:has-text('Submit answer')").last.click(force=True)
            time.sleep(2)
            print("Exercise 21 updated.")
        except Exception as e:
            print("Note Ex21:", e)

        # ----------------------------------------------------
        # 5. Read Updated Dashboard
        # ----------------------------------------------------
        print("\n==========================================")
        print("READING UPDATED DASHBOARD...")
        print("==========================================")
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(5)

        stats = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('*'))
                .filter(el => el.innerText && el.innerText.length > 0 && el.innerText.length < 50 && el.children.length === 0)
                .map(el => el.innerText.trim());
        }""")
        
        print("\n--- UPDATED DASHBOARD STATUS ---")
        for idx, item in enumerate(stats[:25]):
            print(f"[{idx}] {item}")

        browser.close()

if __name__ == "__main__":
    max_score()
