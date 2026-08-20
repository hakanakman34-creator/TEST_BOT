import sys
from rich.console import Console
from rich.theme import Theme

custom_theme = Theme({
    "info": "cyan",
    "warning": "yellow",
    "error": "bold red",
    "success": "bold green",
    "highlight": "bold magenta",
    "dim": "dim white",
})

console = Console(theme=custom_theme)

def log_info(msg: str):
    console.print(f"[info][INFO][/info] {msg}")

def log_success(msg: str):
    console.print(f"[success][SUCCESS][/success] {msg}")

def log_warning(msg: str):
    console.print(f"[warning][WARNING][/warning] {msg}")

def log_error(msg: str):
    console.print(f"[error][ERROR][/error] {msg}")

def log_step(title: str):
    console.print(f"\n[highlight]==> {title}[/highlight]")
