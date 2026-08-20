import os
import yaml
import time
from pathlib import Path
from typing import Dict, Any, Optional

from src.utils.logger import log_info, log_success, log_warning, log_error, log_step, console
from src.browser.browser_manager import BrowserManager
from src.browser.actions import BrowserActions
from src.scraper.extractor import ContentExtractor
from src.scraper.kb_builder import KnowledgeBaseBuilder
from src.solver.llm_client import LLMClient
from src.solver.code_solver import CodeExerciseSolver, CANONICAL_SOLUTIONS
from src.solver.quiz_solver import QuizSolver
from src.solver.idea_generator import IdeaGenerator

# Mapping each exercise number to its corresponding section URL and title
EXERCISE_MAP = {
    1: {"url": "https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", "title": "Exercise 1: Listing pineapple routes", "type": "code"},
    2: {"url": "https://buildingai.elementsofai.com/Getting-started-with-AI/optimization", "title": "Exercise 2: Pineapple route emissions", "type": "code"},
    3: {"url": "https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", "title": "Exercise 3: Reach the highest summit", "type": "code"},
    4: {"url": "https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", "title": "Exercise 4: Probabilities", "type": "code"},
    5: {"url": "https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", "title": "Exercise 5: Warm-up Temperature", "type": "code"},
    6: {"url": "https://buildingai.elementsofai.com/Getting-started-with-AI/hill-climbing", "title": "Exercise 6: Simulated Annealing", "type": "code"},
    7: {"url": "https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", "title": "Exercise 7: Flip the coin", "type": "code"},
    8: {"url": "https://buildingai.elementsofai.com/Dealing-with-Uncertainty/probability-fundamentals", "title": "Exercise 8: Fishing in the Nordics", "type": "code"},
    9: {"url": "https://buildingai.elementsofai.com/Dealing-with-Uncertainty/the-bayes-rule", "title": "Exercise 9: Block or not", "type": "code"},
    10: {"url": "https://buildingai.elementsofai.com/Dealing-with-Uncertainty/naive-bayes-classifier", "title": "Exercise 10: Naive Bayes classifier", "type": "code"},
    11: {"url": "https://buildingai.elementsofai.com/Machine-Learning/linear-regression", "title": "Exercise 11: Real estate price predictions", "type": "code"},
    12: {"url": "https://buildingai.elementsofai.com/Machine-Learning/linear-regression", "title": "Exercise 12: Least squares", "type": "code"},
    13: {"url": "https://buildingai.elementsofai.com/Machine-Learning/linear-regression", "title": "Exercise 13: Predictions with more data", "type": "code"},
    14: {"url": "https://buildingai.elementsofai.com/Machine-Learning/linear-regression", "title": "Exercise 14: Training data vs test data", "type": "code"},
    15: {"url": "https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", "title": "Exercise 15: Vector distances", "type": "code"},
    16: {"url": "https://buildingai.elementsofai.com/Machine-Learning/the-nearest-neighbor-method", "title": "Exercise 16: Nearest neighbor", "type": "code"},
    17: {"url": "https://buildingai.elementsofai.com/Machine-Learning/working-with-text", "title": "Exercise 17: Bag of words", "type": "code"},
    18: {"url": "https://buildingai.elementsofai.com/Machine-Learning/working-with-text", "title": "Exercise 18: TF-IDF", "type": "code"},
    19: {"url": "https://buildingai.elementsofai.com/Machine-Learning/overfitting", "title": "Exercise 19: Looking out for overfitting", "type": "code"},
    20: {"url": "https://buildingai.elementsofai.com/Neural-Networks", "title": "Exercise 20: Logistic regression", "type": "code"},
    21: {"url": "https://buildingai.elementsofai.com/Neural-Networks", "title": "Exercise 21: Neural networks", "type": "code"},
    22: {"url": "https://buildingai.elementsofai.com/Conclusion", "title": "Exercise 22: Your AI idea", "type": "project"},
}

class EducationerOrchestrator:
    def __init__(self, config_path: str = "./config/config.yaml"):
        self.config = self._load_config(config_path)
        self.llm_client = LLMClient(
            model_name=self.config.get("llm", {}).get("model", "gemini-3.7-flash"),
            temperature=self.config.get("llm", {}).get("temperature", 0.1)
        )
        self.kb_builder = KnowledgeBaseBuilder(self.config.get("scraper", {}).get("output_dir", "./data/knowledge_base"))
        self.extractor = ContentExtractor()
        self.code_solver = CodeExerciseSolver(self.llm_client)
        self.quiz_solver = QuizSolver(self.llm_client)
        self.idea_generator = IdeaGenerator(self.llm_client)
        
        self.browser_manager = BrowserManager(
            headless=self.config.get("browser", {}).get("headless", False),
            slow_mo=self.config.get("browser", {}).get("slow_mo_ms", 100)
        )

    def _load_config(self, path: str) -> Dict[str, Any]:
        p = Path(path)
        if p.exists():
            with open(p, "r", encoding="utf-8") as f:
                return yaml.safe_load(f) or {}
        return {}

    def scrape_all_chapters(self):
        """
        Scrape all course materials and build the local Knowledge Base.
        """
        log_step("STEP 1: Scraping Course Content & Building Local Knowledge Base...")
        chapters = self.browser_manager.get_course_structure()
        
        for item in chapters:
            ch_num = item["chapter"]
            sec_num = item["section"]
            title = item["title"]
            url = item["url"]

            log_info(f"Navigating to Chapter {ch_num}, Section {sec_num}: {title} ({url})")
            try:
                self.browser_manager.page.goto(url, wait_until="domcontentloaded", timeout=20000)
                time.sleep(3)
                
                # Get raw HTML
                html_content = self.browser_manager.page.content()
                
                # Extract clean markdown
                extracted = self.extractor.extract_article_content(html_content, title=title, url=url)
                
                # Save to KB and SQLite
                self.kb_builder.save_section(
                    chapter_num=ch_num,
                    section_num=sec_num,
                    title=title,
                    url=url,
                    markdown_content=extracted["markdown"],
                    html_content=extracted["html"]
                )
            except Exception as e:
                log_warning(f"Failed to scrape {url}: {e}")

        # Generate complete course book
        book_file = self.kb_builder.export_complete_course_book()
        log_success(f"Full Course Guidebook ready at: {book_file}")

    def complete_all_exercises(self):
        """
        Iterate through exercises, solve and submit them.
        """
        log_step("STEP 2: Solving and Completing Course Exercises...")
        track = self.config.get("solver", {}).get("track_difficulty", "intermediate")
        auto_submit = self.config.get("solver", {}).get("auto_submit", True)
        actions = BrowserActions(self.browser_manager.page)
        
        last_url = ""
        for ex_num, meta in EXERCISE_MAP.items():
            url = meta["url"]
            title = meta["title"]
            ex_type = meta["type"]
            
            log_step(f"Processing Exercise {ex_num}: {title}...")

            # Navigate to page if not already on it
            if self.browser_manager.page.url != url:
                log_info(f"Navigating to {url}...")
                self.browser_manager.page.goto(url, wait_until="domcontentloaded", timeout=20000)
                time.sleep(3)

            # Query context from KB
            context = self.kb_builder.query_context(title)

            if ex_type == "project":
                log_info("Generating Final Project Idea (Exercise 22)...")
                idea = self.idea_generator.generate()
                actions.fill_idea_form(idea)
                if auto_submit:
                    actions.click_submit_or_run()
                continue

            # Switch difficulty tab if visible
            try:
                track_tab = self.browser_manager.page.locator(f"div:has-text('{track.capitalize()}'), button:has-text('{track.capitalize()}')").first
                if track_tab.is_visible():
                    track_tab.click()
                    time.sleep(1)
            except Exception:
                pass

            # Code solution
            code_solution = self.code_solver.solve(
                exercise_num=ex_num,
                title=title,
                starter_code="",
                track=track,
                context=context
            )

            # Enter code into editor
            log_info(f"Submitting Python code solution for Exercise {ex_num}...")
            actions.set_monaco_code(code_solution)
            
            if auto_submit:
                actions.click_submit_or_run()
                time.sleep(3)

        log_success("All exercises completed and submitted!")

    def run(self):
        """
        Execute full end-to-end automation workflow.
        """
        console.rule("[bold cyan]Educationer PRO - Automated Learning & Exam Solver[/bold cyan]")
        
        try:
            self.browser_manager.start()
            
            email = os.getenv("ELEMENTS_OF_AI_EMAIL", self.config.get("auth", {}).get("email", ""))
            password = os.getenv("ELEMENTS_OF_AI_PASSWORD", self.config.get("auth", {}).get("password", ""))
            self.browser_manager.login(email=email, password=password)

            self.scrape_all_chapters()
            self.complete_all_exercises()

            log_step("SUMMARY REPORT")
            log_success("🎉 Educationer PRO successfully completed the entire course workflow!")
            log_info(f"Knowledge Base Location: {self.kb_builder.base_dir}")
            log_info(f"Complete Guidebook: {self.kb_builder.base_dir / 'Elements_of_AI_Building_AI_Full_Course_Book.md'}")
            log_info(f"SQLite DB: {self.kb_builder.db_path}")
            
        except Exception as e:
            log_error(f"Execution encountered an error: {e}")
            import traceback
            traceback.print_exc()
        finally:
            self.browser_manager.close()
