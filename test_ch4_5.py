from playwright.sync_api import sync_playwright
import time
from src.solver.code_solver import CANONICAL_SOLUTIONS
from src.solver.idea_generator import DEFAULT_AI_IDEA

def test_ch4_ch5():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()

        # Login
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        # 1. Exercise 20
        print("\n--- Exercise 20 ---")
        page.goto("https://buildingai.elementsofai.com/Neural-Networks/logistic-regression", wait_until="domcontentloaded")
        time.sleep(3)
        print("URL:", page.url)
        print("Visible sections:", [s.get_attribute("id") for s in page.locator("section[id]").all()])

        # 2. Exercise 21
        print("\n--- Exercise 21 ---")
        page.goto("https://buildingai.elementsofai.com/Neural-Networks/from-logistic-regression-to-neural-networks", wait_until="domcontentloaded")
        time.sleep(3)
        print("URL:", page.url)
        print("Visible sections:", [s.get_attribute("id") for s in page.locator("section[id]").all()])

        # 3. Exercise 22
        print("\n--- Exercise 22 ---")
        page.goto("https://buildingai.elementsofai.com/Conclusion/your-ai-idea", wait_until="domcontentloaded")
        time.sleep(3)
        print("URL:", page.url)
        print("Visible sections:", [s.get_attribute("id") for s in page.locator("section[id]").all()])
        print("Textareas count:", page.locator("textarea, input[type='text']").count())

        browser.close()

if __name__ == "__main__":
    test_ch4_ch5()
