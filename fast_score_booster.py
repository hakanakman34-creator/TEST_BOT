import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def boost_score():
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

        actions = [
            # Ex 4
            ("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", 4, [["Shaking hard in the beginning", "gradually less and less"]]),
            # Ex 6
            ("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", 6, [["we only accept new solutions when they are better"], ["we accept all new solutions"]]),
            # Ex 7
            ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", 7, [["0.25"], ["0.0625"]]),
            # Ex 9
            ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/the-bayes-rule", 9, [["97.6%", "0.976", "64"]]),
            # Ex 11
            ("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", 11, [["271,250 eur", "271250"], ["492,750 eur", "492750"], ["10 square meters"]]),
            # Ex 16
            ("https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", 16, [["purple"], ["blue"], ["prominent class"]]),
            # Ex 18
            ("https://buildingai.elementsofai.com/Machine-Learning/working-with-text", 18, [["1/6"], ["1/9", "2/9"], ["4/3", "3/4"], ["0.22", "0.02"]]),
            # Ex 21
            ("https://buildingai.elementsofai.com/Neural-Networks/from-logistic-regression-to-neural-networks", 21, [["5"], ["4", "3"], ["3.848", "8.6"], ["0.002", "None"], ["sigmoid"], ["0.98", "1"]]),
        ]

        current_url = ""
        for url, ex_id, groups_kws in actions:
            try:
                if page.url != url:
                    page.goto(url, wait_until="domcontentloaded")
                    time.sleep(2)

                sec = page.locator(f'section[id="{ex_id}"]').first
                if not sec.is_visible():
                    continue

                sec.scroll_into_view_if_needed()
                time.sleep(0.5)

                choice_groups = sec.locator(".css-wuocdz").all()
                for g_idx, kws in enumerate(groups_kws):
                    if g_idx < len(choice_groups):
                        g = choice_groups[g_idx]
                        for opt in g.locator(".css-ysulxw, div[class*='e1li3m6d7'], label").all():
                            if any(k.lower() in opt.inner_text().lower() for k in kws):
                                opt.click(force=True)
                                time.sleep(0.2)
                                break

                # Click Submit answer
                sub = sec.locator("div:has-text('Submit answer')").last
                if sub.is_visible():
                    sub.click(force=True)
                    time.sleep(1.5)
                print(f"Updated Exercise {ex_id}")
            except Exception as e:
                print(f"Note on {ex_id}: {e}")

        # Check Final Stats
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
    boost_score()
