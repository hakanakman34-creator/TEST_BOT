import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

def submit_repo(repo_url="https://github.com/kelleci1111/Educationer-PRO"):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        print("[LOGIN] Authenticating as Hakan Akman...")
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        # Conclusion / Your AI idea
        print("Opening Exercise 22...")
        page.goto("https://buildingai.elementsofai.com/Conclusion/your-ai-idea", wait_until="domcontentloaded")
        time.sleep(3)

        repo_input = page.locator("input[placeholder*='Github Repo URL'], input[type='text']").first
        if repo_input.is_visible():
            repo_input.fill(repo_url)
            print(f"Filled Github Repo URL: {repo_url}")
            time.sleep(1)

            btn = page.locator("div:has-text('Submit answer'), div:has-text('Submit'), button:has-text('Submit')").last
            if btn.is_visible():
                btn.click(force=True)
                print("Submitted Exercise 22 with GitHub Repo URL!")
                time.sleep(4)

        page.screenshot(path="./data/logs/ex22_submitted.png")
        browser.close()

if __name__ == "__main__":
    url = sys.argv[1] if len(sys.argv) > 1 else "https://github.com/kelleci1111/Educationer-PRO"
    submit_repo(url)
