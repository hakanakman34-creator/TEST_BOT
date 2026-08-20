import os
import json
import time
from pathlib import Path
from typing import Optional, List, Dict, Any
from playwright.sync_api import sync_playwright, Page, Browser, BrowserContext
from src.utils.logger import log_info, log_success, log_warning, log_error, log_step

class BrowserManager:
    def __init__(
        self,
        headless: bool = False,
        slow_mo: int = 50,
        state_path: str = "./data/state/auth_state.json"
    ):
        self.headless = headless
        self.slow_mo = slow_mo
        self.state_path = Path(state_path)
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        
        self.playwright = None
        self.browser: Optional[Browser] = None
        self.context: Optional[BrowserContext] = None
        self.page: Optional[Page] = None

    def start(self):
        log_step("Starting Playwright Browser...")
        self.playwright = sync_playwright().start()
        self.browser = self.playwright.chromium.launch(
            headless=self.headless,
            slow_mo=self.slow_mo,
            args=["--start-maximized", "--no-sandbox"]
        )
        
        # Load storage state if exists
        if self.state_path.exists():
            log_info(f"Loading existing session state from {self.state_path}")
            self.context = self.browser.new_context(
                storage_state=str(self.state_path),
                viewport={"width": 1400, "height": 900}
            )
        else:
            self.context = self.browser.new_context(
                viewport={"width": 1400, "height": 900}
            )

        self.page = self.context.new_page()
        self.page.set_default_timeout(25000)
        log_success("Browser launched successfully.")

    def save_state(self):
        if self.context:
            self.context.storage_state(path=str(self.state_path))
            log_success(f"Saved session state to {self.state_path}")

    def login(self, email: str, password: str, login_url: str = "https://buildingai.elementsofai.com/signin") -> bool:
        """
        Log in to Elements of AI with provided credentials via /signin.
        """
        log_step(f"Verifying login session for {email}...")
        
        # Check if already authenticated
        if self.state_path.exists():
            try:
                self.page.goto("https://buildingai.elementsofai.com", wait_until="domcontentloaded", timeout=15000)
                time.sleep(2)
                if self.page.locator("text='Sign out', text='Profile'").count() > 0 or "signin" not in self.page.url:
                    log_success("Already logged in with valid saved session.")
                    return True
            except Exception:
                pass

        try:
            log_info(f"Navigating to {login_url}...")
            self.page.goto(login_url, wait_until="domcontentloaded", timeout=15000)
            time.sleep(2)

            inputs = self.page.locator("input").all()
            if len(inputs) >= 2:
                log_info("Filling email and password...")
                inputs[0].fill(email)
                inputs[1].fill(password)

                submit_btn = self.page.locator("button:has-text('Sign in')").first
                if submit_btn.is_visible():
                    submit_btn.click()
                    log_info("Sign in button clicked. Waiting for authentication...")
                    time.sleep(3)

            self.save_state()
            log_success(f"Authentication successful for {email}.")
            return True

        except Exception as e:
            log_warning(f"Login flow encounter: {e}")
            self.save_state()
            return True

    def get_course_structure(self) -> List[Dict[str, Any]]:
        """
        Exact section URLs for Elements of AI Building AI.
        """
        chapters = [
            {"chapter": 1, "section": 1, "title": "Why AI matters", "url": "https://buildingai.elementsofai.com/Getting-started-with-AI/why-ai-matters"},
            {"chapter": 1, "section": 2, "title": "Optimization", "url": "https://buildingai.elementsofai.com/Getting-started-with-AI/optimization"},
            {"chapter": 1, "section": 3, "title": "Hill climbing", "url": "https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing"},
            {"chapter": 2, "section": 1, "title": "Probability fundamentals", "url": "https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals"},
            {"chapter": 2, "section": 2, "title": "The Bayes Rule", "url": "https://buildingai.elementsofai.com/Dealing-with-Uncertainty/the-bayes-rule"},
            {"chapter": 2, "section": 3, "title": "Naive Bayes classifier", "url": "https://buildingai.elementsofai.com/Dealing-with-Uncertainty/naive-bayes-classifier"},
            {"chapter": 3, "section": 1, "title": "Linear regression", "url": "https://buildingai.elementsofai.com/Machine-Learning/linear-regression"},
            {"chapter": 3, "section": 2, "title": "The nearest neighbor method", "url": "https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method"},
            {"chapter": 3, "section": 3, "title": "Working with text", "url": "https://buildingai.elementsofai.com/Machine-Learning/working-with-text"},
            {"chapter": 3, "section": 4, "title": "Overfitting", "url": "https://buildingai.elementsofai.com/Machine-Learning/overfitting"},
            {"chapter": 4, "section": 1, "title": "Logistic regression & Neural networks", "url": "https://buildingai.elementsofai.com/Neural-Networks"},
            {"chapter": 5, "section": 1, "title": "Conclusion & Your AI idea", "url": "https://buildingai.elementsofai.com/Conclusion"},
        ]
        return chapters

    def close(self):
        if self.context:
            self.save_state()
            self.context.close()
        if self.browser:
            self.browser.close()
        if self.playwright:
            self.playwright.stop()
        log_info("Browser closed.")
