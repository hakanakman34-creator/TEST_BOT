import re
from bs4 import BeautifulSoup
from markdownify import markdownify as md

class ContentExtractor:
    def __init__(self):
        pass

    def clean_katex(self, soup: BeautifulSoup) -> BeautifulSoup:
        """
        Convert KaTeX math elements to clean LaTeX text format: $...$ or $$...$$
        """
        for annotation in soup.find_all("annotation", {"encoding": "application/x-tex"}):
            latex_text = annotation.get_text().strip()
            # If parent is a display equation
            is_display = bool(annotation.find_parent(class_=re.compile(r'katex-display', re.I)))
            delimiter = "$$" if is_display else "$"
            
            # Replace the top-level katex span with readable latex string
            katex_span = annotation.find_parent(class_="katex")
            if katex_span:
                katex_span.replace_with(f" {delimiter}{latex_text}{delimiter} ")
            else:
                annotation.replace_with(f" {delimiter}{latex_text}{delimiter} ")

        # Remove any remaining raw mathml / katex-html duplicates if any
        for tag in soup.find_all(class_=re.compile(r'katex-html|katex-mathml', re.I)):
            tag.decompose()

        return soup

    def extract_article_content(self, html: str, title: str = "", url: str = "") -> dict:
        """
        Extract clean markdown and sanitized HTML from the page.
        """
        soup = BeautifulSoup(html, "html.parser")
        
        # Remove navigation, headers, footers, script, style tags
        for tag in soup.find_all(["script", "style", "nav", "header", "footer", "noscript", "svg"]):
            tag.decompose()

        # Find the main content area (often <main>, <article>, or primary div container)
        main_content = soup.find("main") or soup.find("article") or soup.find("div", {"id": "__next"}) or soup

        # Clean math and formulas
        main_content = self.clean_katex(main_content)

        # Get sanitized HTML
        clean_html = str(main_content)

        # Convert to Markdown
        markdown_text = md(
            clean_html,
            heading_style="ATX",
            code_language="python",
            bullets="-",
            strip=["button", "input"]
        )

        # Clean extra newlines and spaces
        markdown_text = re.sub(r'\n{3,}', '\n\n', markdown_text).strip()

        # Add title header if present
        header_block = f"# {title}\n\n**Source:** {url}\n\n---\n\n" if title else ""
        full_markdown = header_block + markdown_text

        return {
            "title": title,
            "url": url,
            "html": clean_html,
            "markdown": full_markdown
        }
