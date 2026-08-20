from playwright.sync_api import sync_playwright
import time
import json
from pathlib import Path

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
]

def inspect():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Login
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        for url, ex_list in PAGES:
            print(f"\n====================\nURL: {url}")
            page.goto(url, wait_until="domcontentloaded")
            time.sleep(3)

            for ex_id in ex_list:
                section = page.locator(f'section[id="{ex_id}"]').first
                if not section.is_visible():
                    print(f"Exercise {ex_id}: NOT VISIBLE")
                    continue

                info = page.evaluate("""(id) => {
                    const sec = document.querySelector(`section[id="${id}"]`);
                    if (!sec) return null;
                    const tabs = Array.from(sec.querySelectorAll('div')).filter(d => ['Beginner', 'Intermediate', 'Advanced'].includes(d.innerText.trim())).map(d => d.innerText.trim());
                    const inputs = Array.from(sec.querySelectorAll('input, textarea')).map(i => ({ type: i.type, placeholder: i.placeholder, value: i.value }));
                    const buttons = Array.from(sec.querySelectorAll('button, div')).filter(b => ['Submit answer', 'Test answer', 'Run code', 'Plot'].some(w => b.innerText.trim() === w)).map(b => b.innerText.trim());
                    const text = sec.innerText.slice(0, 300);
                    return { tabs, inputs, buttons, text };
                }""", ex_id)
                print(f"Exercise {ex_id}: Tabs={info['tabs']}, Inputs={len(info['inputs'])}, Buttons={info['buttons']}")
                print(f"Sample text: {info['text'][:120]}...\n")

        browser.close()

if __name__ == "__main__":
    inspect()
