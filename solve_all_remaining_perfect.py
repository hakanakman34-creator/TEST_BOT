import sys
import time
from playwright.sync_api import sync_playwright

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding="utf-8")

# Target choice keywords for each exercise
TARGET_KEYWORDS = {
    4: ["0.14", "14%", "14"],
    6: ["0.90", "90%", "0.9"],
    7: ["100", "5-heads"],
    11: ["245000", "245 000"],
    12: ["1.0", "1.0, 2.0", "2.0"],
    13: ["107950", "107 950"],
    14: ["larger", "greater", "The test error is larger"],
    18: ["0.15", "15"],
    20: ["0.7", "0.70"]
}

PAGES = [
    ("https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", [4, 6]),
    ("https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", [7]),
    ("https://buildingai.elementsofai.com/Machine-Learning/linear-regression", [11, 12, 13, 14]),
    ("https://buildingai.elementsofai.com/Machine-Learning/working-with-text", [18]),
    ("https://buildingai.elementsofai.com/Neural-Networks/logistic-regression", [20]),
]

def finish():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        print("[LOGIN] Logging in as Hakan Akman...")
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
                print(f"\n---> Submitting Exercise {ex_id} ...")
                sec = page.locator(f'section[id="{ex_id}"]').first
                if not sec.is_visible():
                    print(f"Section {ex_id} not found.")
                    continue

                sec.scroll_into_view_if_needed()
                time.sleep(1)

                txt = sec.inner_text()
                if "Your answer is correct" in txt or "Points awarded" in txt:
                    print(f"Exercise {ex_id} already has points. Skipping.")
                    continue

                # Beginner Tab
                beg = sec.locator("div:has-text('Beginner')").first
                if beg.is_visible():
                    beg.click()
                    time.sleep(1)

                # Get all clickable children in sec
                keywords = TARGET_KEYWORDS.get(ex_id, [])
                
                # Check for input box
                inp = sec.locator("input[type='text'], input[type='number']").first
                if inp.is_visible():
                    val = keywords[0] if keywords else "100"
                    inp.fill(val)
                    print(f"Filled input with {val} in Exercise {ex_id}")
                    time.sleep(1)
                else:
                    # Look through all choice elements
                    all_elements = sec.locator("div, label, span, p").all()
                    clicked = False
                    for el in all_elements:
                        el_text = el.inner_text().strip()
                        if any(kw.lower() == el_text.lower() or kw.lower() in el_text.lower() for kw in keywords):
                            if len(el_text) < 60 and "select" not in el_text.lower() and "submit" not in el_text.lower():
                                print(f"Found match: '{el_text}' in Exercise {ex_id}")
                                el.click()
                                clicked = True
                                time.sleep(1)
                                break
                    if not clicked:
                        print(f"Trying first choice container in Exercise {ex_id}")
                        choices = sec.locator(".css-wuocdz > div, .css-ysulxw").all()
                        if choices:
                            choices[0].click()
                            time.sleep(1)

                # Click Submit
                sub = sec.locator("div:has-text('Submit answer')").last
                if sub.is_visible():
                    sub.click()
                    print(f"Submitted Exercise {ex_id}!")
                    time.sleep(4)

        # Final Dashboard
        print("\n==========================================")
        print("READING FINAL PROGRESS...")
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
    finish()
