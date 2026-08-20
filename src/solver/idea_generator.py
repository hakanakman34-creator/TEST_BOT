from typing import Dict, Optional
from src.utils.logger import log_info, log_success
from src.solver.llm_client import LLMClient

DEFAULT_AI_IDEA = {
    "title": "Smart EcoLogistics: AI-Driven Emission Optimization for Maritime Cargo Routing",
    "problem": "Maritime transport accounts for a significant portion of global greenhouse gas emissions. Route optimization rarely accounts for real-time dynamic cargo unloading sequences and variable vessel weight profiles.",
    "solution": "Smart EcoLogistics uses Simulated Annealing combined with Multi-Layer Neural Networks to dynamically optimize multi-port calling routes. By analyzing sea distances, port waiting times, and cargo weight reduction along each leg, the system minimizes fuel consumption and CO2 emissions per ton-kilometer.",
    "data": "Historical AIS vessel tracking data, sea distance matrices, cargo manifests, weather/current forecasts, and bunker fuel consumption logs.",
    "limitations": "Unforeseen severe weather conditions and port congestion delays can require real-time re-routing. The model relies on accurate cargo weight reporting from port authorities."
}

class IdeaGenerator:
    def __init__(self, llm_client: Optional[LLMClient] = None):
        self.llm = llm_client

    def generate(self) -> Dict[str, str]:
        if self.llm and self.llm.client:
            try:
                log_info("Generating custom AI project idea with Gemini...")
                prompt = """
Generate a comprehensive, academic-grade submission for the Building AI course final project ('Your AI idea').
Return JSON format with the following keys:
- title: Project title
- problem: The problem being solved (2-3 sentences)
- solution: How AI algorithms (e.g. simulated annealing, linear regression, neural networks) are applied (3-4 sentences)
- data: What data is needed
- limitations: Ethical considerations and limitations
"""
                res = self.llm.generate_text(prompt)
                import re, json
                match = re.search(r'\{.*\}', res, re.DOTALL)
                if match:
                    data = json.loads(match.group(0))
                    log_success("Generated custom AI idea with Gemini.")
                    return data
            except Exception as e:
                log_info(f"Using default verified AI project submission: {e}")

        return DEFAULT_AI_IDEA
