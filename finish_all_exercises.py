import sys
import time
from playwright.sync_api import sync_playwright
from src.solver.code_solver import CANONICAL_SOLUTIONS

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

# Map of pages and exercises to complete
EXERCISES_TODO = [
    # Chapter 1
    ("https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", 2),
    ("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", 3),
    ("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", 4),
    ("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", 6),
    # Chapter 2
    ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", 7),
    ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", 8),
    ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/naive-bayes-classifier", 10),
    # Chapter 3
    ("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", 11),
    ("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", 12),
    ("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", 13),
    ("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", 14),
    ("https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", 16),
    ("https://buildingai.elementsofai.com/Machine-Learning/working-with-text", 17),
    ("https://buildingai.elementsofai.com/Machine-Learning/working-with-text", 18),
    ("https://buildingai.elementsofai.com/Machine-Learning/overfitting", 19),
    # Chapter 4
    ("https://buildingai.elementsofai.com/Neural-Networks/logistic-regression", 20),
    ("https://buildingai.elementsofai.com/Neural-Networks/from-logistic-regression-to-neural-networks", 21),
]

def complete_exercise(page, ex_id):
    print(f"\n==========================================")
    print(f"Solving Exercise {ex_id} (Intermediate Python)...")
    print(f"==========================================")

    sec = page.locator(f'section[id="{ex_id}"]').first
    if not sec.is_visible():
        print(f"Section {ex_id} not visible!")
        return

    sec.scroll_into_view_if_needed()
    time.sleep(1)

    sec_text = sec.inner_text()
    if "Your answer is correct" in sec_text or "Points awarded" in sec_text or "100%" in sec_text:
        print(f"Exercise {ex_id} already has points. Skipping.")
        return

    # Click Intermediate tab
    inter_tab = sec.locator("div:has-text('Intermediate')").first
    if inter_tab.is_visible():
        inter_tab.click()
        time.sleep(2)

    # Set Code in Monaco editor
    if ex_id in CANONICAL_SOLUTIONS:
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

    # Click Test / Run / Submit
    test_btn = sec.locator("div:has-text('Test'), div:has-text('Run')").first
    if test_btn.is_visible():
        test_btn.click()
        print(f"Running tests for Exercise {ex_id}...")
        time.sleep(5)

    sub_btn = sec.locator("div:has-text('Submit answer')").last
    if sub_btn.is_visible():
        sub_btn.click()
        print(f"Submitted answer for Exercise {ex_id}!")
        time.sleep(4)

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        print("[LOGIN] Logging in as Hakan Akman...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        current_url = ""
        for page_url, ex_id in EXERCISES_TODO:
            if page.url != page_url:
                print(f"\n📖 Navigating to: {page_url}")
                page.goto(page_url, wait_until="domcontentloaded")
                time.sleep(3)

            complete_exercise(page, ex_id)

        # Check Final Dashboard
        print("\n==========================================")
        print("CHECKING FINAL PROGRESS...")
        print("==========================================")
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(5)

        stats = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('*'))
                .filter(el => el.innerText && el.innerText.length > 0 && el.innerText.length < 50 && el.children.length === 0)
                .map(el => el.innerText.trim());
        }""")
        
        for item in stats[:30]:
            if any(k in item.lower() for k in ['greetings', 'progress', 'correct', 'exercises completed', 'beginner', 'intermediate', 'advanced', '%', '/ 21']):
                print(f"  -> {item}")

        browser.close()

if __name__ == "__main__":
    run()
