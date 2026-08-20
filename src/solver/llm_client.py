import os
import re
import json
import time
from typing import Optional, Dict, Any, List
from dotenv import load_dotenv
from src.utils.logger import log_info, log_warning, log_error, log_success

load_dotenv()

class LLMClient:
    def __init__(self, model_name: str = "gemini-3.7-flash", temperature: float = 0.1):
        self.api_key = os.getenv("GEMINI_API_KEY", "").strip()
        self.model_name = model_name
        self.temperature = temperature
        self.client = None
        self.fallback_models = ["gemini-3.7-flash", "gemini-3.6-flash", "gemini-3.7-pro"]
        self._setup()

    def _setup(self):
        if not self.api_key:
            log_info("GEMINI_API_KEY not configured. Built-in algorithmic solver & knowledge base fallback will be active.")
            return

        try:
            from google import genai
            self.client = genai.Client(api_key=self.api_key)
            log_success(f"Initialized Google GenAI Client (Primary Model: {self.model_name})")
        except Exception as e:
            log_error(f"Failed to configure Google GenAI Client: {e}")
            self.client = None

    def generate_text(self, prompt: str, system_instruction: Optional[str] = None) -> str:
        if not self.client:
            raise ValueError("Gemini API key is not configured.")

        full_prompt = f"{system_instruction}\n\n{prompt}" if system_instruction else prompt
        
        # Build candidate list with primary model first
        candidates = [self.model_name] + [m for m in self.fallback_models if m != self.model_name]

        for model in candidates:
            for attempt in range(2):
                try:
                    response = self.client.models.generate_content(
                        model=model,
                        contents=full_prompt
                    )
                    if response and response.text:
                        return response.text.strip()
                except Exception as e:
                    log_warning(f"Model '{model}' attempt {attempt+1} failed: {e}. Trying next...")
                    time.sleep(1.5)

        raise RuntimeError("Failed to get response from Gemini API across all models.")

    def solve_quiz(self, question: str, options: list, context: str = "") -> dict:
        prompt = f"""
You are an expert AI professor solving a quiz for the course 'Elements of AI: Building AI'.
Based on the question and optional background context, select the single best correct answer.

CONTEXT:
{context}

QUESTION:
{question}

OPTIONS:
{json.dumps(options, ensure_ascii=False, indent=2)}

Return your answer strictly in JSON format as follows:
{{
  "selected_option_index": 0,
  "selected_option_text": "...",
  "explanation": "..."
}}
"""
        try:
            res_text = self.generate_text(prompt)
            match = re.search(r'\{.*\}', res_text, re.DOTALL)
            if match:
                return json.loads(match.group(0))
        except Exception as e:
            log_warning(f"LLM quiz solving error: {e}")

        return {"selected_option_index": 0, "selected_option_text": options[0] if options else "", "explanation": "Fallback"}

    def solve_python_exercise(self, title: str, starter_code: str, instructions: str, context: str = "") -> str:
        prompt = f"""
You are an expert Python developer and AI algorithm instructor.
Complete the missing code for the following 'Elements of AI: Building AI' programming exercise.

EXERCISE TITLE: {title}

INSTRUCTIONS:
{instructions}

RELEVANT CONTEXT / THEORY:
{context}

STARTER CODE:
```python
{starter_code}
```

RULES:
1. Provide the FULL, complete Python code ready to run.
2. Follow the instructions and comments in the starter code precisely.
3. Do not include markdown explanation, return ONLY the raw python code inside a single ```python ... ``` block.
"""
        res_text = self.generate_text(prompt)
        match = re.search(r'```(?:python)?\s*(.*?)\s*```', res_text, re.DOTALL)
        if match:
            return match.group(1).strip()
        return res_text.strip()
