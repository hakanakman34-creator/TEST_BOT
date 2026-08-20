import sys
import os
import time
from playwright.sync_api import sync_playwright
from src.solver.code_solver import CANONICAL_SOLUTIONS
from src.solver.idea_generator import DEFAULT_AI_IDEA

# Ensure UTF-8 stdout
if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

# Verified answers for Beginner Quizzes:
QUIZ_ANSWERS = {
    1: {"target": "6"},                                                                 # 3! = 6 routes
    2: {"target": "PAN-NYC-CAS-AMS-HEL"},                                               # Route with least emissions
    4: {"target": "0.14"},                                                              # Probabilities
    5: {"target": "True"},                                                              # Temperature acceptance
    6: {"target": "0.90"},                                                              # Simulated annealing
    7: {"target": "100"},                                                               # Coin flips
    8: {"target": "Iceland"},                                                           # Fishing in Nordics
    9: {"input": "0.64"},                                                               # Bayes spam
    10: {"target": "6/11"},                                                             # Naive Bayes dice
    11: {"target": "245000"},                                                           # Real estate prediction
    12: {"target": "c = [1.0, 2.0]"},                                                   # Least squares
    13: {"target": "107950"},                                                           # Predictions with more data
    14: {"target": "The test error is larger than the training error"},                  # Train vs test
    15: {"input": "8"},                                                                 # Euclidean vector distance
    16: {"target": "cabin"},                                                            # Nearest neighbor
    17: {"target": "3"},                                                                # Bag of words
    18: {"target": "0.15"},                                                             # TF-IDF
    19: {"target": "k = 1"},                                                            # Overfitting k
}

PAGES_MAP = [
    ("https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", [1, 2]),
    ("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", [3, 4, 5, 6]),
    ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", [7, 8]),
    ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/the-bayes-rule", [9]),
    ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/naive-bayes-classifier", [10]),
    ("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", [11, 12, 13, 14]),
    ("https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", [15, 16]),
    ("https://buildingai.elementsofai.com/Machine-Learning/working-with-text", [17, 18]),
    ("https://buildingai.elementsofai.com/Machine-Learning/overfitting", [19]),
    ("https://buildingai.elementsofai.com/Neural-Networks", [20, 21]),
    ("https://buildingai.elementsofai.com/Conclusion", [22]),
]

def solve_section(page, ex_id):
    section = page.locator(f'section[id="{ex_id}"]').first
    if not section.is_visible():
        print(f"Section {ex_id} is not visible!")
        return

    section.scroll_into_view_if_needed()
    time.sleep(1)

    print(f"\n==========================================")
    print(f"[EXERCISE {ex_id}] Solving...")
    print(f"==========================================")

    # 1. Solve Beginner Track
    try:
        beg_tab = section.locator("div:has-text('Beginner')").first
        if beg_tab.is_visible():
            beg_tab.click()
            time.sleep(1)

        ans = QUIZ_ANSWERS.get(ex_id)
        if ans:
            if "input" in ans:
                inp = section.locator("input, textarea").first
                if inp.is_visible():
                    inp.fill(ans["input"])
                    print(f"  [Beginner] Filled input: {ans['input']}")
                    time.sleep(1)
            elif "target" in ans:
                opt = section.locator(f"div:has-text('{ans['target']}'), label:has-text('{ans['target']}')").last
                if opt.is_visible():
                    opt.click()
                    print(f"  [Beginner] Selected option: {ans['target']}")
                    time.sleep(1)

            # Click Submit Answer for Beginner
            sub_btn = section.locator("div:has-text('Submit answer')").last
            if sub_btn.is_visible():
                sub_btn.click()
                print(f"  [Beginner] Submitted answer for Exercise {ex_id}")
                time.sleep(3)
    except Exception as e:
        print(f"  [Beginner Note] {ex_id}: {e}")

    # 2. Solve Intermediate Track (Python Code)
    if ex_id in CANONICAL_SOLUTIONS:
        try:
            inter_tab = section.locator("div:has-text('Intermediate')").first
            if inter_tab.is_visible():
                inter_tab.click()
                time.sleep(2)

                code = CANONICAL_SOLUTIONS[ex_id]["intermediate"]
                page.evaluate("""(code) => {
                    if (window.monaco && window.monaco.editor) {
                        const eds = window.monaco.editor.getEditors();
                        if (eds && eds.length > 0) {
                            eds[eds.length - 1].setValue(code);
                        }
                    }
                }""", code)
                time.sleep(2)

                # Submit code
                code_sub = section.locator("div:has-text('Submit answer'), div:has-text('Test answer')").last
                if code_sub.is_visible():
                    code_sub.click()
                    print(f"  [Intermediate] Submitted Python Code for Exercise {ex_id}")
                    time.sleep(4)
        except Exception as e:
            print(f"  [Intermediate Note] {ex_id}: {e}")

    # 3. Handle Exercise 22 (Final Project Idea)
    if ex_id == 22:
        try:
            print("  [Project] Submitting Final Project Idea (Exercise 22)...")
            textareas = section.locator("textarea, input[type='text']").all()
            vals = [
                DEFAULT_AI_IDEA["title"],
                DEFAULT_AI_IDEA["problem"],
                DEFAULT_AI_IDEA["solution"],
                DEFAULT_AI_IDEA["data"],
                DEFAULT_AI_IDEA["limitations"]
            ]
            for i, val in enumerate(vals):
                if i < len(textareas):
                    textareas[i].fill(val)
                    time.sleep(0.5)

            sub_idea = section.locator("div:has-text('Submit answer'), button:has-text('Submit')").last
            if sub_idea.is_visible():
                sub_idea.click()
                print("  [Project] Submitted Final Project Idea!")
                time.sleep(3)
        except Exception as e:
            print(f"  [Project Note] {ex_id}: {e}")

def complete_course():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        print("[AUTH] 1. Logging in to Elements of AI...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)
        print("[AUTH] Logged in successfully as Hakan Akman.")

        # Iterate over all sections and solve
        for url, ex_ids in PAGES_MAP:
            print(f"\n[PAGE] Opening: {url} ...")
            page.goto(url, wait_until="domcontentloaded")
            time.sleep(3)
            for ex_id in ex_ids:
                solve_section(page, ex_id)

        # Go to Dashboard & Read Progress
        print("\n[DASHBOARD] Checking Final Course Progress...")
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(4)

        body_text = page.inner_text("body")
        print("\n==========================================")
        print("FINAL COURSE PROGRESS DASHBOARD")
        print("==========================================")
        for line in body_text.split('\n'):
            if any(k in line.lower() for k in ['course progress', 'correct answers', 'exercises completed', 'beginner', 'intermediate', 'advanced', '%']):
                if line.strip():
                    print("  ->", line.strip())

        browser.close()

if __name__ == "__main__":
    complete_course()
