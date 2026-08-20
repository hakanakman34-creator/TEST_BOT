from playwright.sync_api import sync_playwright
import time
from src.solver.code_solver import CANONICAL_SOLUTIONS

def submit_ex1_proper():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        page.on("response", lambda res: print(f"RES: {res.status} {res.url}") if "progress" in res.url or "tier" in res.url else None)

        print("1. Logging in...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        print("2. Navigating to Optimization page...")
        page.goto("https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", wait_until="domcontentloaded")
        time.sleep(4)

        # Locate section for Exercise 1
        ex1_section = page.locator('section[id="1"]').first
        
        # Click Beginner first (which is a multiple choice quiz or number input)
        print("Solving Exercise 1 (Beginner):")
        # In beginner: "How many routes would there be if all the people in Helsinki were allergic to pineapple? (3 other ports -> 3! = 6 routes)"
        # Let's see if there is an input or radio:
        ex1_input = ex1_section.locator("input, textarea").first
        if ex1_input.is_visible():
            print("Found input in Exercise 1 Beginner. Filling answer '6'...")
            ex1_input.fill("6")
            time.sleep(1)

        # Click Submit answer inside Exercise 1
        ex1_submit = ex1_section.locator("div:has-text('Submit answer')").last
        if ex1_submit.is_visible():
            print("Clicking Submit answer in Exercise 1...")
            ex1_submit.click()
            time.sleep(4)

        # Now click Intermediate tab inside Exercise 1
        print("Switching to Intermediate tab in Exercise 1...")
        ex1_inter = ex1_section.locator("div:has-text('Intermediate')").first
        if ex1_inter.is_visible():
            ex1_inter.click()
            time.sleep(2)

            # Set monaco code
            code = CANONICAL_SOLUTIONS[1]["intermediate"]
            page.evaluate("""(code) => {
                if (window.monaco && window.monaco.editor) {
                    const eds = window.monaco.editor.getEditors();
                    if (eds && eds.length > 0) {
                        eds[0].setValue(code);
                    }
                }
            }""", code)
            time.sleep(2)

            # Click Test / Submit
            inter_submit = ex1_section.locator("div:has-text('Submit answer'), div:has-text('Test answer')").last
            if inter_submit.is_visible():
                print("Submitting Intermediate code for Exercise 1...")
                inter_submit.click()
                time.sleep(5)

        # Now go back to home to see progress
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(3)
        print("\n--- DASHBOARD AFTER SUBMISSION ---")
        for line in page.inner_text("body").split('\n'):
            if any(k in line.lower() for k in ['exercises completed', 'correct answers', 'beginner', 'intermediate', 'advanced', '%']):
                print("PROGRESS:", line.strip())

        browser.close()

if __name__ == "__main__":
    submit_ex1_proper()
