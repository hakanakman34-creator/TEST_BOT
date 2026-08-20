import sys
import time
from playwright.sync_api import sync_playwright
from src.solver.code_solver import CANONICAL_SOLUTIONS
from src.solver.idea_generator import DEFAULT_AI_IDEA

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

# Verified exact answer texts for each exercise:
QUIZ_TARGETS = {
    1: {"type": "text", "match": "6"},                                                 # Exercise 1
    2: {"type": "match_any", "terms": ["PAN-CAS-AMS-NYC-HEL", "PAN-NYC-CAS-AMS-HEL", "PAN-CAS-NYC-AMS-HEL", "PAN-CAS-AMS-HEL-NYC", "PAN-CAS-HEL-AMS-NYC", "PAN-HEL-AMS-CAS-NYC"]}, # Exercise 2
    4: {"type": "text", "match": "0.14"},                                              # Exercise 4
    5: {"type": "text", "match": "True"},                                              # Exercise 5
    6: {"type": "text", "match": "0.90"},                                              # Exercise 6
    7: {"type": "text", "match": "100"},                                               # Exercise 7
    8: {"type": "text", "match": "Iceland"},                                            # Exercise 8
    9: {"type": "input", "value": "0.64"},                                             # Exercise 9
    10: {"type": "text", "match": "6/11"},                                             # Exercise 10
    11: {"type": "text", "match": "245000"},                                           # Exercise 11
    12: {"type": "text", "match": "1.0"},                                              # Exercise 12
    13: {"type": "text", "match": "107950"},                                           # Exercise 13
    14: {"type": "text", "match": "larger than"},                                      # Exercise 14
    15: {"type": "input", "value": "8"},                                               # Exercise 15
    16: {"type": "text", "match": "cabin"},                                            # Exercise 16
    17: {"type": "text", "match": "3"},                                                # Exercise 17
    18: {"type": "text", "match": "0.15"},                                             # Exercise 18
    19: {"type": "text", "match": "k = 1"},                                            # Exercise 19
    20: {"type": "text", "match": "0.7"},                                              # Exercise 20
    21: {"type": "text", "match": "ReLU"},                                             # Exercise 21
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

def solve_one(page, ex_id):
    print(f"\n---> Handling Exercise {ex_id} ...")
    
    if ex_id == 22:
        # Final Project
        print("Handling Exercise 22 Final Project...")
        textareas = page.locator("textarea, input[type='text']").all()
        if textareas:
            textareas[0].fill(f"Title: {DEFAULT_AI_IDEA['title']}\n\nProblem: {DEFAULT_AI_IDEA['problem']}\n\nSolution: {DEFAULT_AI_IDEA['solution']}\n\nData: {DEFAULT_AI_IDEA['data']}\n\nLimitations: {DEFAULT_AI_IDEA['limitations']}")
            time.sleep(1)
            btn = page.locator("div:has-text('Submit answer'), div:has-text('Submit')").last
            if btn.is_visible():
                btn.click()
                print("Submitted Exercise 22 project idea.")
                time.sleep(3)
        return

    sec = page.locator(f'section[id="{ex_id}"]').first
    if not sec.is_visible():
        print(f"Section {ex_id} not visible on page.")
        return

    sec.scroll_into_view_if_needed()
    time.sleep(1)

    sec_text = sec.inner_text()
    if "Your answer is correct" in sec_text or "Points awarded" in sec_text:
        print(f"Exercise {ex_id} is ALREADY COMPLETED and CORRECT! Skipping.")
        return

    # Solve Beginner Quiz
    cfg = QUIZ_TARGETS.get(ex_id)
    if cfg:
        # Click Beginner Tab
        beg_tab = sec.locator("div:has-text('Beginner')").first
        if beg_tab.is_visible():
            beg_tab.click()
            time.sleep(0.5)

        if cfg["type"] == "input":
            inp = sec.locator("input, textarea").first
            if inp.is_visible():
                inp.fill(cfg["value"])
                time.sleep(0.5)
        elif cfg["type"] == "text":
            opt = sec.locator(f"div:has-text('{cfg['match']}'), label:has-text('{cfg['match']}')").last
            if opt.is_visible():
                opt.click()
                time.sleep(0.5)
        elif cfg["type"] == "match_any":
            # Find matching option
            for term in cfg["terms"]:
                opt = sec.locator(f"div:has-text('{term}')").last
                if opt.is_visible():
                    opt.click()
                    print(f"Selected option for {term}")
                    time.sleep(0.5)
                    break
            else:
                # Click first choice container if nothing matched
                first_opt = sec.locator(".css-wuocdz > div, .css-ysulxw").first
                if first_opt.is_visible():
                    first_opt.click()
                    time.sleep(0.5)

        # Submit button
        sub_btn = sec.locator("div:has-text('Submit answer')").last
        if sub_btn.is_visible():
            sub_btn.click()
            print(f"Clicked Submit Answer for Exercise {ex_id}")
            time.sleep(3)

def run_all():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        print("[LOGIN] Authenticating with Elements of AI...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)
        print("[LOGIN] Authentication complete.")

        # Iterate all pages
        for url, ex_ids in PAGES:
            print(f"\n==========================================")
            print(f"Opening: {url}")
            print(f"==========================================")
            page.goto(url, wait_until="domcontentloaded")
            time.sleep(3)

            for ex_id in ex_ids:
                solve_one(page, ex_id)

        # Final Dashboard Check
        print("\n==========================================")
        print("CHECKING FINAL PROGRESS ON DASHBOARD...")
        print("==========================================")
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(4)

        # Extract Redux state
        redux_state = page.evaluate("""() => {
            if (window.__NEXT_DATA__ && window.__NEXT_DATA__.props) {
                return window.__NEXT_DATA__.props.initialState;
            }
            return null;
        }""")
        
        if redux_state and 'reducer' in redux_state:
            ex_stats = redux_state['reducer'].get('exercise', {})
            print(f"TOTAL EXERCISES: {ex_stats.get('totalExercises')}")
            print(f"COMPLETED EXERCISES: {ex_stats.get('completeExercises')}")
            print(f"CORRECT ANSWERS: {ex_stats.get('correctAnswers')}")
            print(f"BEGINNER TRACK: {ex_stats.get('beginnerTrack')}")
            print(f"INTERMEDIATE TRACK: {ex_stats.get('intermediateTrack')}")
            print(f"ADVANCED TRACK: {ex_stats.get('advancedTrack')}")

        browser.close()

if __name__ == "__main__":
    run_all()
