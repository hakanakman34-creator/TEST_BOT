from playwright.sync_api import sync_playwright
import time
from pathlib import Path
from src.solver.code_solver import CANONICAL_SOLUTIONS

def test_submit_ex1():
    Path("./data/logs").mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=100) # Headed so it is visual
        context = browser.new_context(
            storage_state="./data/state/auth_state.json",
            viewport={"width": 1400, "height": 900}
        )
        page = context.new_page()

        print("1. Navigating to Optimization page...")
        page.goto("https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", wait_until="domcontentloaded")
        time.sleep(3)

        # Check if logged in
        print("Logged in check:", page.locator("text='Sign out', text='Profile'").count() > 0)

        # Scroll to Exercise 1
        ex1 = page.locator("#1, h2:has-text('Exercise 1')").first
        if ex1.is_visible():
            ex1.scroll_into_view_if_needed()
            time.sleep(1)

        # Look at the Exercise 1 tabs (Beginner / Intermediate / Advanced)
        tabs = page.locator("#1 ~ div, .css-ozsa63, div:has-text('Beginner')").all()
        print("Exercise 1 visible tabs:", [t.inner_text().strip() for t in tabs if t.is_visible()])

        # Click Intermediate tab
        inter_tab = page.locator("div:has-text('Intermediate'), button:has-text('Intermediate'), span:has-text('Intermediate')").first
        if inter_tab.is_visible():
            print("Clicking Intermediate tab...")
            inter_tab.click()
            time.sleep(2)

        # Get code solution for Exercise 1
        solution = CANONICAL_SOLUTIONS[1]["intermediate"]
        print("Code solution length:", len(solution))

        # Check if Monaco Editor or Textarea exists
        editor = page.locator(".monaco-editor, .view-lines, textarea").first
        if editor.is_visible():
            print("Found editor. Setting code...")
            # Use evaluate to set monaco value
            set_res = page.evaluate("""(code) => {
                if (window.monaco && window.monaco.editor) {
                    const eds = window.monaco.editor.getEditors();
                    if (eds && eds.length > 0) {
                        eds[0].setValue(code);
                        return true;
                    }
                }
                return false;
            }""", solution)
            print("Monaco JS setValue result:", set_res)
            time.sleep(1)

        page.screenshot(path="./data/logs/ex1_code_entered.png")

        # Find submit button
        submit_btn = page.locator("button:has-text('Submit answer'), button:has-text('Test answer'), div:has-text('Submit answer')").first
        print("Submit button visible:", submit_btn.is_visible())
        if submit_btn.is_visible():
            print("Clicking Submit answer...")
            submit_btn.click()
            time.sleep(5)
            page.screenshot(path="./data/logs/ex1_after_submit.png")

        # Check for results or badges
        print("Page URL:", page.url)
        browser.close()

if __name__ == "__main__":
    test_submit_ex1()
