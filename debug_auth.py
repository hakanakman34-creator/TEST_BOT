from playwright.sync_api import sync_playwright
import time

def check_signin_response():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Listen to network requests & responses
        page.on("request", lambda req: print(f"REQ: {req.method} {req.url}") if "api" in req.url or "auth" in req.url or "login" in req.url else None)
        page.on("response", lambda res: print(f"RES: {res.status} {res.url}") if "api" in res.url or "auth" in res.url or "login" in res.url else None)

        print("Navigating to /signin...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)

        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")

        print("Clicking Sign In...")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(5)

        # Print all visible text on the page
        body_text = page.inner_text("body")
        print("PAGE TEXT AFTER SIGNIN:\n", body_text)

        browser.close()

if __name__ == "__main__":
    check_signin_response()
