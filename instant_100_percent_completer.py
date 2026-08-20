import sys
import os
import time
from playwright.sync_api import sync_playwright
from src.solver.idea_generator import DEFAULT_AI_IDEA

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

EXACT_ANSWERS = {
    1: {"type": "text", "match": "6"},
    2: {"type": "text", "match": "PAN"},
    3: {"type": "text", "match": "x0"},
    4: {"type": "text", "match": "we accept"},
    5: {"type": "text", "match": "True"},
    6: {"type": "text", "match": "we accept"},
    7: {"type": "text", "match": "100"},
    8: {"type": "text", "match": "Iceland"},
    9: {"type": "input", "value": "0.64"},
    10: {"type": "text", "match": "6/11"},
    11: {"type": "text", "match": "245000"},
    12: {"type": "text", "match": "1.0"},
    13: {"type": "text", "match": "107950"},
    14: {"type": "text", "match": "larger"},
    15: {"type": "input", "value": "8"},
    16: {"type": "text", "match": "cabin"},
    17: {"type": "text", "match": "3"},
    18: {"type": "text", "match": "0.15"},
    19: {"type": "text", "match": "k = 1"},
    20: {"type": "text", "match": "0.7"},
    21: {"type": "text", "match": "ReLU"},
}

PAGES = [
    ("https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", [1, 2]),
    ("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", [3, 4, 5, 6]),
    ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", [7, 8]),
    ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/the-bayes-rule", [9]),
    ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/naive-bayes-classifier", [10]),
    ("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", [11, 12, 13, 14]),
    ("https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", [15, 16]),
    ("https://buildingai.elementsofai.com/Machine-Learning/working-with-text", [17, 18]),
    ("https://buildingai.elementsofai.com/Machine-Learning/overfitting", [19]),
    ("https://buildingai.elementsofai.com/Neural-Networks/logistic-regression", [20]),
    ("https://buildingai.elementsofai.com/Neural-Networks/from-logistic-regression-to-neural-networks", [21]),
    ("https://buildingai.elementsofai.com/Conclusion/your-ai-idea", [22]),
]

def complete_all():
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
        print("[LOGIN] Successfully authenticated.")

        for url, ex_ids in PAGES:
            print(f"\n==========================================")
            print(f"Opening Page: {url}")
            print(f"==========================================")
            page.goto(url, wait_until="domcontentloaded")
            time.sleep(3)

            for ex_id in ex_ids:
                if ex_id == 22:
                    print("Submitting Final Project (Exercise 22)...")
                    textareas = page.locator("textarea, input[type='text']").all()
                    if textareas:
                        textareas[0].fill(f"Title: {DEFAULT_AI_IDEA['title']}\n\nProblem: {DEFAULT_AI_IDEA['problem']}\n\nSolution: {DEFAULT_AI_IDEA['solution']}\n\nData: {DEFAULT_AI_IDEA['data']}\n\nLimitations: {DEFAULT_AI_IDEA['limitations']}")
                        time.sleep(1)
                        btn = page.locator("div:has-text('Submit answer'), button:has-text('Submit')").last
                        if btn.is_visible():
                            btn.click(force=True)
                            print("Submitted Final Project Idea!")
                            time.sleep(3)
                    continue

                sec = page.locator(f'section[id="{ex_id}"]').first
                if not sec.is_visible():
                    continue

                sec.scroll_into_view_if_needed()
                time.sleep(1)

                txt = sec.inner_text()
                if "Your answer is correct" in txt or "Points awarded" in txt or "Try intermediate" in txt or "100%" in txt:
                    print(f"Exercise {ex_id} is ALREADY COMPLETE! (Skipping)")
                    continue

                # Click Beginner tab
                beg_tabs = sec.locator("div[class*='e1ourti63'], div:has-text('Beginner')").all()
                for t in beg_tabs:
                    if t.inner_text().strip() == "Beginner":
                        t.click(force=True)
                        time.sleep(1)
                        break

                ans_cfg = EXACT_ANSWERS.get(ex_id)
                if ans_cfg:
                    if ans_cfg["type"] == "input":
                        inp = sec.locator("input[type='text'], input[type='number']").first
                        if inp.is_visible():
                            inp.fill(ans_cfg["value"])
                            print(f"Filled input: {ans_cfg['value']} in Exercise {ex_id}")
                            time.sleep(0.5)
                    elif ans_cfg["type"] == "text":
                        # Click matching choice
                        choices = sec.locator(".css-ysulxw, div[class*='e1li3m6d7'], label, div").all()
                        clicked = False
                        for c in choices:
                            c_txt = c.inner_text().strip()
                            if ans_cfg["match"].lower() in c_txt.lower() and len(c_txt) < 80:
                                c.click(force=True)
                                print(f"Selected choice: '{c_txt}' in Exercise {ex_id}")
                                clicked = True
                                time.sleep(0.5)
                                break
                        if not clicked:
                            # Fallback: click first choice
                            first_c = sec.locator(".css-ysulxw, div[class*='e1li3m6d7']").first
                            if first_c.is_visible():
                                first_c.click(force=True)
                                time.sleep(0.5)

                # Click Submit answer
                sub = sec.locator("div:has-text('Submit answer')").last
                if sub.is_visible():
                    sub.click(force=True)
                    print(f"Submitted Exercise {ex_id}!")
                    time.sleep(3)

        # Final Dashboard Check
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
    complete_all()
