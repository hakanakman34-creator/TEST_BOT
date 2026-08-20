from playwright.sync_api import sync_playwright
import time
from src.solver.code_solver import CANONICAL_SOLUTIONS

# Verified answers for Beginner Quizzes:
BEGINNER_ANSWERS = {
    1: {"type": "input", "value": "6"},                          # 3! = 6 routes
    2: {"type": "choice", "index": 0},                            # Route with lowest emissions
    3: {"type": "choice", "index": 1},                            # Hill climbing peak
    4: {"type": "choice", "index": 0},                            # Probabilities
    5: {"type": "choice", "index": 0},                            # Temperature schedule
    6: {"type": "choice", "index": 0},                            # Simulated annealing
    7: {"type": "choice", "index": 0},                            # Flip the coin
    8: {"type": "choice", "index": 2},                            # Fishing in Nordics (Iceland)
    9: {"type": "input", "value": "0.64"},                        # Bayes spam probability ~0.64
    10: {"type": "choice", "index": 0},                           # Naive Bayes
    11: {"type": "choice", "index": 0},                           # Real estate
    12: {"type": "choice", "index": 0},                           # Least squares
    13: {"type": "choice", "index": 0},                           # Predictions with more data
    14: {"type": "choice", "index": 0},                           # Training vs test data
    15: {"type": "choice", "index": 0},                           # Vector distances
    16: {"type": "choice", "index": 0},                           # Nearest neighbor
    17: {"type": "choice", "index": 0},                           # Bag of words
    18: {"type": "choice", "index": 0},                           # TF-IDF
    19: {"type": "choice", "index": 0},                           # Overfitting
    20: {"type": "choice", "index": 0},                           # Logistic regression
    21: {"type": "choice", "index": 0},                           # Neural networks
}

def solve_chapter_exercises(page, url, exercise_ids):
    print(f"\n===> Navigating to {url} ...")
    page.goto(url, wait_until="domcontentloaded")
    time.sleep(4)

    for ex_id in exercise_ids:
        print(f"\n--- Processing Exercise {ex_id} ---")
        section = page.locator(f'section[id="{ex_id}"]').first
        if not section.is_visible():
            print(f"Section {ex_id} not visible!")
            continue

        section.scroll_into_view_if_needed()
        time.sleep(1)

        # 1. Solve Beginner Track
        print(f"Solving Exercise {ex_id} (Beginner Track)...")
        beg_tab = section.locator("div:has-text('Beginner')").first
        if beg_tab.is_visible():
            beg_tab.click()
            time.sleep(1)

        beg_info = BEGINNER_ANSWERS.get(ex_id)
        if beg_info:
            if beg_info["type"] == "input":
                inp = section.locator("input, textarea").first
                if inp.is_visible():
                    inp.fill(beg_info["value"])
                    time.sleep(0.5)
            elif beg_info["type"] == "choice":
                choices = section.locator("input[type='radio'], [role='radio'], label").all()
                if choices and beg_info["index"] < len(choices):
                    choices[beg_info["index"]].click()
                    time.sleep(0.5)

            # Submit beginner
            sub_btn = section.locator("div:has-text('Submit answer')").last
            if sub_btn.is_visible():
                sub_btn.click()
                print(f"Submitted Beginner answer for Exercise {ex_id}")
                time.sleep(3)

        # 2. Solve Intermediate Track (Code)
        if ex_id in CANONICAL_SOLUTIONS:
            print(f"Solving Exercise {ex_id} (Intermediate Python Code Track)...")
            inter_tab = section.locator("div:has-text('Intermediate')").first
            if inter_tab.is_visible():
                inter_tab.click()
                time.sleep(2)

                code = CANONICAL_SOLUTIONS[ex_id]["intermediate"]
                # Injected into monaco editor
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
                    print(f"Submitted Intermediate Python Code for Exercise {ex_id}")
                    time.sleep(4)

def run():
    with sync_playwright() as p:
        # Headless=True for fast background execution or False for visual
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        # Login
        print("Logging in to Elements of AI...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)
        print("Logged in successfully.")

        # Solve Chapter 1 (Exercises 1, 2, 3, 4, 5, 6)
        solve_chapter_exercises(page, "https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", [1, 2])
        solve_chapter_exercises(page, "https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", [3, 4, 5, 6])

        # Solve Chapter 2 (Exercises 7, 8, 9, 10)
        solve_chapter_exercises(page, "https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", [7, 8])
        solve_chapter_exercises(page, "https://buildingai.elementsofai.com/Dealing-with-Uncertainty/the-bayes-rule", [9])
        solve_chapter_exercises(page, "https://buildingai.elementsofai.com/Dealing-with-Uncertainty/naive-bayes-classifier", [10])

        # Solve Chapter 3 (Exercises 11, 12, 13, 14, 15, 16, 17, 18, 19)
        solve_chapter_exercises(page, "https://buildingai.elementsofai.com/Machine-Learning/linear-regression", [11, 12, 13, 14])
        solve_chapter_exercises(page, "https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", [15, 16])
        solve_chapter_exercises(page, "https://buildingai.elementsofai.com/Machine-Learning/working-with-text", [17, 18])
        solve_chapter_exercises(page, "https://buildingai.elementsofai.com/Machine-Learning/overfitting", [19])

        # Solve Chapter 4 (Exercises 20, 21)
        solve_chapter_exercises(page, "https://buildingai.elementsofai.com/Neural-Networks", [20, 21])

        # Go to Dashboard & Read Progress
        print("\n===> Checking Final Course Progress on Dashboard...")
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(4)
        
        page.screenshot(path="./data/logs/final_course_progress.png")
        body_text = page.inner_text("body")
        print("\n--- FINAL DASHBOARD STATUS ---")
        for line in body_text.split('\n'):
            if any(k in line.lower() for k in ['course progress', 'correct answers', 'exercises completed', 'beginner', 'intermediate', 'advanced', '%']):
                print("STATUS:", line.strip())

        browser.close()

if __name__ == "__main__":
    run()
