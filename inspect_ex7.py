from playwright.sync_api import sync_playwright
import time

def inspect_ex7():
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

        # Probabilities
        page.goto("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", wait_until="domcontentloaded")
        time.sleep(3)

        sec7 = page.locator('section[id="7"]').first
        sec7.locator("div[class*='e1ourti63']:has-text('Beginner')").first.click(force=True)
        time.sleep(2)

        opts = page.evaluate("""() => {
            const sec7 = document.querySelector('section[id="7"]');
            return Array.from(sec7.querySelectorAll('*')).map(el => ({
                tag: el.tagName,
                text: el.innerText.trim(),
                className: el.className
            })).filter(x => x.text.length > 0 && x.text.length < 80);
        }""")
        print("EXERCISE 7 BEGINNER ELEMENTS:")
        for o in opts:
            print("  ", o)

        browser.close()

if __name__ == "__main__":
    inspect_ex7()
