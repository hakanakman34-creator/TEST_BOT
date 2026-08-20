from playwright.sync_api import sync_playwright
import time

EX2_CODE = """portnames = ["PAN", "AMS", "CAS", "NYC", "HEL"]

D = [
    [0,8943,8019,3652,10545],
    [8943,0,2619,6317,2078],
    [8019,2619,0,5836,4939],
    [3652,6317,5836,0,7825],
    [10545,2078,4939,7825,0]
]

co2 = 0.020

def main():
    port1 = 0
    for port2 in range(1, 5):
        for port3 in range(1, 5):
            for port4 in range(1, 5):
                for port5 in range(1, 5):
                    route = [port1, port2, port3, port4, port5]
                    if len(set(route)) == 5:
                        distance = D[route[0]][route[1]] + D[route[1]][route[2]] + D[route[2]][route[3]] + D[route[3]][route[4]]
                        emissions = distance * co2
                        print(' '.join([portnames[i] for i in route]) + " %.1f kg" % emissions)

main()"""

def test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(permissions=["clipboard-read", "clipboard-write"])
        page = context.new_page()

        # Login
        page.goto("https://buildingai.elementsofai.com/signin", wait_until="domcontentloaded")
        time.sleep(2)
        inputs = page.locator("input").all()
        inputs[0].fill("hakanakman34@gmail.com")
        inputs[1].fill("43Ataece34*")
        page.locator("button:has-text('Sign in')").first.click()
        time.sleep(4)

        # Optimization
        page.goto("https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", wait_until="domcontentloaded")
        time.sleep(3)

        sec2 = page.locator('section[id="2"]').first
        sec2.scroll_into_view_if_needed()
        time.sleep(1)

        sec2.locator("div:has-text('Intermediate')").first.click()
        time.sleep(2)

        # Select all and paste via clipboard
        editor = sec2.locator(".view-lines, textarea").first
        if editor.is_visible():
            editor.click()
            time.sleep(0.5)
            page.keyboard.press("Control+A")
            time.sleep(0.2)
            # Write to clipboard & paste
            page.evaluate("(code) => navigator.clipboard.writeText(code)", EX2_CODE)
            time.sleep(0.2)
            page.keyboard.press("Control+V")
            time.sleep(1)

        print("Clicking Test button in Exercise 2...")
        sec2.locator("div:has-text('Test')").last.click()
        time.sleep(6)

        print("SEC 2 RESULT AFTER CLIPBOARD PASTE:\n", sec2.inner_text()[-400:])

        # Click Submit answer if visible
        sub = sec2.locator("div:has-text('Submit answer')").last
        if sub.is_visible():
            print("Clicking Submit answer in Exercise 2...")
            sub.click()
            time.sleep(4)

        browser.close()

if __name__ == "__main__":
    test()
