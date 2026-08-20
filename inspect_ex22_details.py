import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def inspect_ex22():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        # Login
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        # Conclusion / Your AI idea
        page.goto("https://buildingai.elementsofai.com/Conclusion/your-ai-idea", wait_until="domcontentloaded")
        time.sleep(3)

        inputs = page.locator("input, textarea").all()
        print(f"\nINPUT FIELDS COUNT: {len(inputs)}")
        for idx, inp in enumerate(inputs):
            print(f"[{idx}] tag={inp.evaluate('el => el.tagName')} type={inp.get_attribute('type')} placeholder={inp.get_attribute('placeholder')} value={inp.input_value()}")

        # Exercise text
        ex_container = page.locator("section[id='22'], div[class*='css-']").all()
        for c in ex_container:
            t = c.inner_text().strip()
            if "Exercise" in t and "AI idea" in t:
                print("\nEXERCISE INSTRUCTIONS:\n", t[:1000])
                break

        browser.close()

if __name__ == "__main__":
    inspect_ex22()
