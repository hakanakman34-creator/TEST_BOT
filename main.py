import argparse
import sys
from src.orchestrator import EducationerOrchestrator
from src.utils.logger import log_info, log_success, console

def parse_args():
    parser = argparse.ArgumentParser(
        description="Educationer PRO: Automated Learning Material Harvester & AI Exam Solver"
    )
    parser.add_argument(
        "--mode",
        choices=["all", "scrape", "solve"],
        default="all",
        help="Execution mode: 'all' (scrape & solve), 'scrape' (knowledge base only), 'solve' (exercises only)"
    )
    parser.add_argument(
        "--headless",
        action="store_true",
        default=False,
        help="Run browser in background headless mode (default: False for live visual view)"
    )
    parser.add_argument(
        "--track",
        choices=["beginner", "intermediate", "advanced"],
        default="intermediate",
        help="Exercise track difficulty"
    )
    parser.add_argument(
        "--model",
        default="gemini-2.5-flash",
        help="Gemini LLM model name (e.g. gemini-3.7-flash, gemini-2.5-flash)"
    )
    return parser.parse_args()

def main():
    args = parse_args()
    
    orchestrator = EducationerOrchestrator()
    
    # Override settings from CLI
    if args.headless:
        orchestrator.config["browser"]["headless"] = True
    if args.track:
        orchestrator.config["solver"]["track_difficulty"] = args.track
    if args.model:
        orchestrator.config["llm"]["model"] = args.model

    if args.mode == "scrape":
        orchestrator.browser_manager.start()
        email = orchestrator.config.get("auth", {}).get("email", "")
        password = orchestrator.config.get("auth", {}).get("password", "")
        orchestrator.browser_manager.login(email=email, password=password)
        orchestrator.scrape_all_chapters()
        orchestrator.browser_manager.close()
    elif args.mode == "solve":
        orchestrator.browser_manager.start()
        email = orchestrator.config.get("auth", {}).get("email", "")
        password = orchestrator.config.get("auth", {}).get("password", "")
        orchestrator.browser_manager.login(email=email, password=password)
        orchestrator.complete_all_exercises()
        orchestrator.browser_manager.close()
    else:
        orchestrator.run()

if __name__ == "__main__":
    main()
