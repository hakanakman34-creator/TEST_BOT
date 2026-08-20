from playwright.sync_api import sync_playwright
import time

def test():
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

        # Hill climbing
        page.goto("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", wait_until="domcontentloaded")
        time.sleep(3)

        sec4 = page.locator('section[id="4"]').first
        # Find exact Beginner tab button
        beg_tabs = sec4.locator("div[class*='e1ourti63']").all()
        for t in beg_tabs:
            if t.inner_text().strip() == "Beginner":
                print("Clicking exact Beginner tab...")
                t.click()
                break
        time.sleep(2)

        opts = page.evaluate("""() => {
            const sec4 = document.querySelector('section[id="4"]');
            return Array.from(sec4.querySelectorAll('*')).map(el => ({
                tag: el.tagName,
                text: el.innerText.trim(),
                className: el.className
            })).filter(x => x.text.length > 0 && x.text.length < 50);
        }""")
        print("EXERCISE 4 AFTER EXACT TAB CLICK:")
        for o in opts:
            print("  ", o)

        # Click option with 0.14
        sec4.locator("div:has-text('0.14')").last.click()
        time.sleep(1)
        sec4.locator("div:has-text('Submit answer')").last.click()
        time.sleep(4)

        print("EXERCISE 4 RESULT:\n", sec4.inner_text())

        browser.close()

if __name__ == "__main__":
    test()
