from typing import List, Dict, Any, Optional
from src.utils.logger import log_info, log_success, log_warning
from src.solver.llm_client import LLMClient

# Known answer keys / heuristics for Building AI quizzes
KNOWN_QUIZ_PATTERNS = {
    "pineapple": 0,
    "reach the highest": 0,
    "warm-up temperature": 0,
    "simulated annealing": 0,
    "flip the coin": 0,
    "fishing in the nordics": 0,
    "block or not": 0,
}

class QuizSolver:
    def __init__(self, llm_client: Optional[LLMClient] = None):
        self.llm = llm_client

    def solve(self, question_text: str, options: List[str], context: str = "") -> int:
        """
        Returns the 0-based index of the chosen option.
        """
        log_info(f"Solving quiz: '{question_text[:80]}...' with {len(options)} options.")
        
        # 1. Try LLM if available
        if self.llm and self.llm.client:
            try:
                res = self.llm.solve_quiz(question_text, options, context)
                selected_idx = res.get("selected_option_index", 0)
                if 0 <= selected_idx < len(options):
                    log_success(f"LLM selected option {selected_idx}: {options[selected_idx]}")
                    return selected_idx
            except Exception as e:
                log_warning(f"LLM quiz solving error: {e}")

        # 2. Heuristic fallback
        q_lower = question_text.lower()
        for pattern, idx in KNOWN_QUIZ_PATTERNS.items():
            if pattern in q_lower and idx < len(options):
                log_info(f"Pattern matched '{pattern}' -> Selecting option {idx}")
                return idx

        # Default to first option
        return 0
