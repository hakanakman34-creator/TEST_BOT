from playwright.sync_api import sync_playwright
import time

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
]

def check_uncompleted():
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

        uncompleted = []
        for url, ex_ids in PAGES:
            page.goto(url, wait_until="domcontentloaded")
            time.sleep(2)
            for ex_id in ex_ids:
                sec = page.locator(f'section[id="{ex_id}"]').first
                txt = sec.inner_text() if sec.is_visible() else ""
                if "Your answer is correct" in txt or "Points awarded" in txt or "Try intermediate" in txt or "100%" in txt:
                    print(f"Exercise {ex_id}: [DONE]")
                else:
                    print(f"Exercise {ex_id}: [REMAINING]")
                    uncompleted.append((url, ex_id))

        print("\nUNCOMPLETED EXERCISES:", uncompleted)
        browser.close()

if __name__ == "__main__":
    check_uncompleted()
