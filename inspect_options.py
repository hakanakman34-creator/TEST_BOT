from playwright.sync_api import sync_playwright
import time

def inspect_options():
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

        # Go to Chapter 1 Optimization
        page.goto("https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", wait_until="domcontentloaded")
        time.sleep(3)

        # Inspect all child elements of section 1
        opts = page.evaluate("""() => {
            const sec1 = document.querySelector('section[id="1"]');
            if (!sec1) return [];
            return Array.from(sec1.querySelectorAll('*')).map(el => ({
                tag: el.tagName,
                text: el.innerText.trim(),
                className: el.className
            })).filter(x => x.text.length > 0 && x.text.length < 50);
        }""")
        print("EXERCISE 1 DETAILED ELEMENTS:")
        for o in opts:
            print(o)

        browser.close()

if __name__ == "__main__":
    inspect_options()
