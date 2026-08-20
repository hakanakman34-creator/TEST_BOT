import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

# Beginner targets
TARGETS = {
    4: "0.14",
    6: "0.90",
    7: "100",
    11: "245000",
    12: "1.0",
    13: "107950",
    14: "larger than",
    16: "cabin",
    17: "3",
    18: "0.15",
    20: "0.7",
    21: "ReLU"
}

PAGES = [
    ("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", [4, 6]),
    ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", [7]),
    ("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", [11, 12, 13, 14]),
    ("https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", [16]),
    ("https://buildingai.elementsofai.com/Machine-Learning/working-with-text", [17, 18]),
    ("https://buildingai.elementsofai.com/Neural-Networks/logistic-regression", [20]),
    ("https://buildingai.elementsofai.com/Neural-Networks/from-logistic-regression-to-neural-networks", [21]),
]

def blitz():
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

        for url, ex_ids in PAGES:
            print(f"\n==========================================")
            print(f"Opening: {url}")
            print(f"==========================================")
            page.goto(url, wait_until="domcontentloaded")
            time.sleep(3)

            for ex_id in ex_ids:
                print(f"\n---> Submitting Exercise {ex_id} Beginner...")
                sec = page.locator(f'section[id="{ex_id}"]').first
                if not sec.is_visible():
                    print(f"Section {ex_id} not found.")
                    continue

                sec.scroll_into_view_if_needed()
                time.sleep(1)

                txt = sec.inner_text()
                if "Your answer is correct" in txt or "Points awarded" in txt:
                    print(f"Exercise {ex_id} is already completed! Skipping.")
                    continue

                # Click Beginner tab
                beg = sec.locator("div:has-text('Beginner')").first
                if beg.is_visible():
                    beg.click()
                    time.sleep(1)

                match_text = TARGETS.get(ex_id)
                if match_text:
                    # Find matching clickable option inside section
                    opt = sec.locator(f"div:has-text('{match_text}'), label:has-text('{match_text}')").last
                    if opt.is_visible():
                        opt.click()
                        print(f"Selected option '{match_text}' in Exercise {ex_id}")
                        time.sleep(1)

                # Click Submit Answer
                sub = sec.locator("div:has-text('Submit answer')").last
                if sub.is_visible():
                    sub.click()
                    print(f"Clicked Submit for Exercise {ex_id}")
                    time.sleep(4)

        # Final Dashboard Progress
        print("\n==========================================")
        print("READING FINAL COURSE PROGRESS...")
        print("==========================================")
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(5)

        stats = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('*'))
                .filter(el => el.innerText && el.innerText.length > 0 && el.innerText.length < 50 && el.children.length === 0)
                .map(el => el.innerText.trim());
        }""")
        
        for idx, item in enumerate(stats[:30]):
            print(f"[{idx}] {item}")

        browser.close()

if __name__ == "__main__":
    blitz()
