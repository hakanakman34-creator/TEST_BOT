from playwright.sync_api import sync_playwright
import time

def inspect_clicks():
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

        # Optimization page
        page.goto("https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", wait_until="domcontentloaded")
        time.sleep(4)

        ex1_elements = page.evaluate("""() => {
            const ex1 = document.querySelector('section[id="1"]');
            if (!ex1) return [];
            return Array.from(ex1.querySelectorAll('*')).map(el => ({
                tag: el.tagName,
                text: el.innerText.trim(),
                className: el.className
            })).filter(x => ['Beginner', 'Intermediate', 'Advanced', 'Submit answer', 'Test answer', 'Run code', 'Plot'].some(w => x.text === w));
        }""")
        print("EXERCISE 1 CLICKABLE TARGETS:", ex1_elements)

        browser.close()

if __name__ == "__main__":
    inspect_clicks()
