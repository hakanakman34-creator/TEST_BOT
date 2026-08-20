import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def diagnose_and_complete():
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

        all_pages = [
            ("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", [3, 6]),
            ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/the-bayes-rule", [9]),
            ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/naive-bayes-classifier", [10]),
            ("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", [11, 12, 13, 14]),
            ("https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", [16]),
            ("https://buildingai.elementsofai.com/Machine-Learning/working-with-text", [17, 18]),
            ("https://buildingai.elementsofai.com/Machine-Learning/overfitting", [19]),
            ("https://buildingai.elementsofai.com/Neural-Networks/from-logistic-regression-to-neural-networks", [21])
        ]

        for url, ex_ids in all_pages:
            print(f"\n==========================================")
            print(f"Opening: {url}")
            print(f"==========================================")
            page.goto(url, wait_until="domcontentloaded")
            time.sleep(3)

            for ex_id in ex_ids:
                sec = page.locator(f'section[id="{ex_id}"]').first
                if not sec.is_visible():
                    print(f"Exercise {ex_id} section NOT visible.")
                    continue
                sec.scroll_into_view_if_needed()
                time.sleep(1)

                txt = sec.inner_text()
                print(f"\n--- Exercise {ex_id} Current Status ---")
                has_correct = "Your answer is correct" in txt or "Points awarded" in txt
                print("Already Correct:", has_correct)

                if not has_correct:
                    # Switch to Beginner
                    beg_tab = sec.locator("div[class*='e1ourti63']:has-text('Beginner')").first
                    if beg_tab.is_visible():
                        beg_tab.click(force=True)
                        time.sleep(1)

                    # Look at all choice blocks
                    choice_groups = sec.locator(".css-wuocdz").all()
                    print(f"Choice groups count in Ex {ex_id}:", len(choice_groups))
                    
                    if choice_groups:
                        for g_idx, g in enumerate(choice_groups):
                            items = g.locator(".css-ysulxw, div[class*='e1li3m6d7']").all()
                            print(f"Group {g_idx} items:", [it.inner_text().strip() for it in items])
                            # Click the best choice or first choice
                            if items:
                                items[0].click(force=True)
                                time.sleep(0.5)
                    else:
                        # Fallback for direct choices
                        items = sec.locator(".css-ysulxw, div[class*='e1li3m6d7'], label").all()
                        if items:
                            items[0].click(force=True)
                            time.sleep(0.5)

                    # Click Submit
                    sub = sec.locator("div:has-text('Submit answer')").last
                    if sub.is_visible():
                        sub.click(force=True)
                        print(f"Clicked Submit for Exercise {ex_id}")
                        time.sleep(3)

        # Check Dashboard
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(5)
        stats = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('*'))
                .filter(el => el.innerText && el.innerText.length > 0 && el.innerText.length < 50 && el.children.length === 0)
                .map(el => el.innerText.trim());
        }""")
        print("\n--- DASHBOARD AFTER DIAGNOSTIC RUN ---")
        for idx, s in enumerate(stats[:25]):
            print(f"[{idx}] {s}")

        browser.close()

if __name__ == "__main__":
    diagnose_and_complete()
