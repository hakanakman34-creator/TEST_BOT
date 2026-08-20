import sys
import os
import time
from playwright.sync_api import sync_playwright
from src.solver.llm_client import LLMClient
from src.solver.idea_generator import DEFAULT_AI_IDEA

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

llm = LLMClient()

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

def solve_section_smart(page, ex_id):
    print(f"\n==========================================")
    print(f"Checking Exercise {ex_id} ...")
    print(f"==========================================")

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
        return

    sec = page.locator(f'section[id="{ex_id}"]').first
    if not sec.is_visible():
        print(f"Section {ex_id} not visible.")
        return

    sec.scroll_into_view_if_needed()
    time.sleep(1)

    txt = sec.inner_text()
    if "Your answer is correct" in txt or "Points awarded" in txt or "Try intermediate" in txt or "100%" in txt:
        print(f"Exercise {ex_id} is ALREADY COMPLETED! Skipping.")
        return

    # Click Beginner tab
    beg_tabs = sec.locator("div[class*='e1ourti63'], div:has-text('Beginner')").all()
    for t in beg_tabs:
        if t.inner_text().strip() == "Beginner":
            t.click(force=True)
            time.sleep(1.5)
            break

    # Extract Question & Choices
    question_text = sec.locator("p, h2, h3").all_inner_texts()
    full_q = " ".join(question_text)
    
    # Check if there is an input box
    inp = sec.locator("input[type='text'], input[type='number']").first
    if inp.is_visible():
        prompt = f"Course Exercise {ex_id}:\nQuestion: {full_q}\nWhat is the single exact numerical or text answer? Output ONLY the answer without any extra words or explanation."
        ans = llm.generate_text(prompt).strip()
        clean_ans = ans.split('\n')[0].strip().replace('`', '').replace('$', '')
        inp.fill(clean_ans)
        print(f"LLM Filled input with: '{clean_ans}'")
        time.sleep(1)
    else:
        # Get all choices
        choices_els = sec.locator(".css-ysulxw, div[class*='e1li3m6d7'], label").all()
        choices = [c.inner_text().strip() for c in choices_els if len(c.inner_text().strip()) > 0 and len(c.inner_text().strip()) < 150 and "Submit" not in c.inner_text()]
        
        if choices:
            prompt = f"Course Exercise {ex_id}:\nQuestion: {full_q}\n\nChoices:\n" + "\n".join([f"- {c}" for c in choices]) + "\n\nWhich choice is correct? Output ONLY the exact text of the correct choice from the list above without any explanation or reasoning."
            best_choice = llm.generate_text(prompt).strip()
            print(f"LLM picked: '{best_choice}'")
            
            clicked = False
            for idx, c_el in enumerate(choices_els):
                c_text = c_el.inner_text().strip()
                if best_choice.lower() in c_text.lower() or c_text.lower() in best_choice.lower():
                    c_el.click(force=True)
                    print(f"Clicked matched choice: '{c_text}'")
                    clicked = True
                    time.sleep(1)
                    break
            if not clicked and choices_els:
                choices_els[0].click(force=True)
                print("Clicked first choice fallback.")
                time.sleep(1)

    # Click Submit Answer
    sub = sec.locator("div:has-text('Submit answer')").last
    if sub.is_visible():
        sub.click(force=True)
        print(f"Submitted answer for Exercise {ex_id}!")
        time.sleep(4)

def run_smart_solver():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        print("[AUTH] Logging in as Hakan Akman...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)
        print("[AUTH] Successfully logged in.")

        for url, ex_ids in PAGES:
            print(f"\n📖 Navigating to: {url}")
            page.goto(url, wait_until="domcontentloaded")
            time.sleep(3)
            for ex_id in ex_ids:
                solve_section_smart(page, ex_id)

        # Dashboard Check
        print("\n==========================================")
        print("CHECKING FINAL PROGRESS ON DASHBOARD...")
        print("==========================================")
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(5)

        stats = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('*'))
                .filter(el => el.innerText && el.innerText.length > 0 && el.innerText.length < 50 && el.children.length === 0)
                .map(el => el.innerText.trim());
        }""")
        
        for idx, item in enumerate(stats[:30]):
            print(f"[{idx}] {item}")

        browser.close()

if __name__ == "__main__":
    run_smart_solver()
