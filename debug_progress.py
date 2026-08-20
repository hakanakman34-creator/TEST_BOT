from playwright.sync_api import sync_playwright
import time
import json

def check_progress_api():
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

        # Go to home
        page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded")
        time.sleep(3)

        # Extract Redux state from window.__NEXT_DATA__
        state = page.evaluate("""() => {
            if (window.__NEXT_DATA__ && window.__NEXT_DATA__.props) {
                return window.__NEXT_DATA__.props.initialState;
            }
            return null;
        }""")
        
        if state and 'reducer' in state:
            user_data = state['reducer'].get('user', {})
            exercise_data = state['reducer'].get('exercise', {})
            print("USER ACCOUNT:", user_data.get('account', {}))
            print("TOTAL EXERCISES:", exercise_data.get('totalExercises'))
            print("COMPLETED EXERCISES:", exercise_data.get('completeExercises'))
            print("CORRECT ANSWERS:", exercise_data.get('correctAnswers'))
            print("BEGINNER TRACK:", exercise_data.get('beginnerTrack'))
            print("INTERMEDIATE TRACK:", exercise_data.get('intermediateTrack'))
            print("ADVANCED TRACK:", exercise_data.get('advancedTrack'))

        browser.close()

if __name__ == "__main__":
    check_progress_api()
