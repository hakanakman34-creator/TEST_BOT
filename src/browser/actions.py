import time
from playwright.sync_api import Page
from src.utils.logger import log_info, log_success, log_warning

class BrowserActions:
    def __init__(self, page: Page):
        self.page = page

    def set_monaco_code(self, code_str: str) -> bool:
        """
        Input Python code into Monaco/CodeMirror editor on the page.
        """
        try:
            # Try Monaco editor via JavaScript API first
            monaco_success = self.page.evaluate("""(code) => {
                if (window.monaco && window.monaco.editor) {
                    const editors = window.monaco.editor.getEditors();
                    if (editors && editors.length > 0) {
                        editors[0].setValue(code);
                        return true;
                    }
                }
                return false;
            }""", code_str)

            if monaco_success:
                log_success("Code successfully injected into Monaco Editor via JS API.")
                return True

            # Fallback: Click editor area and paste / type
            editor_locator = self.page.locator(".monaco-editor, .view-lines, textarea").first
            if editor_locator.is_visible():
                editor_locator.click()
                self.page.keyboard.press("Control+A")
                self.page.keyboard.press("Backspace")
                # Insert text
                self.page.keyboard.insert_text(code_str)
                log_success("Code inserted into editor via keyboard input.")
                return True

        except Exception as e:
            log_warning(f"Error setting code in editor: {e}")
            
        return False

    def select_quiz_option(self, option_index: int) -> bool:
        """
        Select a multiple-choice radio or button option.
        """
        try:
            # Find options (radio inputs or label/button items)
            options = self.page.locator("input[type='radio'], [role='radio'], .quiz-option, label").all()
            if options and option_index < len(options):
                options[option_index].click()
                log_success(f"Clicked quiz option at index {option_index}")
                return True
        except Exception as e:
            log_warning(f"Failed to click quiz option {option_index}: {e}")
        return False

    def click_submit_or_run(self) -> bool:
        """
        Find and click 'Submit answer', 'Test', 'Run', or 'Next' buttons.
        """
        try:
            # Try buttons in order of priority
            button_texts = ["Submit answer", "Submit", "Test answer", "Run code", "Check answer"]
            for btn_text in button_texts:
                btn = self.page.locator(f"button:has-text('{btn_text}')").first
                if btn.is_visible() and btn.is_enabled():
                    btn.click()
                    log_success(f"Clicked '{btn_text}' button.")
                    time.sleep(3)
                    return True
        except Exception as e:
            log_warning(f"Error clicking submit button: {e}")
        return False

    def fill_idea_form(self, idea_data: dict) -> bool:
        """
        Fill in the Exercise 22: Your AI Idea textareas.
        """
        try:
            textareas = self.page.locator("textarea, input[type='text']").all()
            values = [
                idea_data.get("title", ""),
                idea_data.get("problem", ""),
                idea_data.get("solution", ""),
                idea_data.get("data", ""),
                idea_data.get("limitations", "")
            ]
            for i, val in enumerate(values):
                if i < len(textareas):
                    textareas[i].fill(val)
                    time.sleep(0.5)
            log_success("Filled in AI Project Idea form.")
            return True
        except Exception as e:
            log_warning(f"Error filling AI idea form: {e}")
            return False
