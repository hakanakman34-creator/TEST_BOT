import os
import sqlite3
from pathlib import Path
from src.utils.logger import log_info, log_success

class KnowledgeBaseBuilder:
    def __init__(self, base_dir: str = "./data/knowledge_base"):
        self.base_dir = Path(base_dir)
        self.md_dir = self.base_dir / "markdown"
        self.html_dir = self.base_dir / "html"
        self.db_path = self.base_dir / "knowledge_base.sqlite"
        
        self.md_dir.mkdir(parents=True, exist_ok=True)
        self.html_dir.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _init_db(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS chapters (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    chapter_num INTEGER,
                    section_num INTEGER,
                    title TEXT,
                    url TEXT,
                    markdown_content TEXT,
                    html_content TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
            # FTS (Full Text Search) index
            cursor.execute("""
                CREATE VIRTUAL TABLE IF NOT EXISTS chapters_fts USING fts5(
                    title,
                    markdown_content,
                    content='chapters',
                    content_rowid='id'
                )
            """)
            conn.commit()

    def save_section(self, chapter_num: int, section_num: int, title: str, url: str, markdown_content: str, html_content: str):
        # Format filenames safely
        safe_title = "".join(c for c in title if c.isalnum() or c in (" ", "_", "-")).strip().replace(" ", "_")
        filename_prefix = f"ch{chapter_num}_sec{section_num}_{safe_title}"
        
        md_file = self.md_dir / f"{filename_prefix}.md"
        html_file = self.html_dir / f"{filename_prefix}.html"

        md_file.write_text(markdown_content, encoding="utf-8")
        html_file.write_text(html_content, encoding="utf-8")

        # Save to SQLite Database
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            # Delete if exists
            cursor.execute("DELETE FROM chapters WHERE chapter_num = ? AND section_num = ?", (chapter_num, section_num))
            cursor.execute("""
                INSERT INTO chapters (chapter_num, section_num, title, url, markdown_content, html_content)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (chapter_num, section_num, title, url, markdown_content, html_content))
            
            # Rebuild FTS
            cursor.execute("INSERT INTO chapters_fts(chapters_fts) VALUES('rebuild')")
            conn.commit()

        log_success(f"Saved Knowledge Base: Chapter {chapter_num}, Section {section_num} - {title}")

    def query_context(self, search_query: str, limit: int = 2) -> str:
        """
        Query the SQLite database for relevant section text to provide as context for quizzes.
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            # Sanitize search_query for FTS5: keep only alphanumeric and spaces
            safe_query = "".join(c if c.isalnum() or c == " " else " " for c in search_query).strip()
            if not safe_query:
                cursor.execute("SELECT title, markdown_content FROM chapters ORDER BY chapter_num, section_num LIMIT ?", (limit,))
            else:
                terms = [f'"{t}"' for t in safe_query.split() if len(t) > 2]
                if terms:
                    fts_query = " OR ".join(terms)
                    cursor.execute("""
                        SELECT c.title, c.markdown_content 
                        FROM chapters c
                        JOIN chapters_fts f ON c.id = f.rowid
                        WHERE chapters_fts MATCH ?
                        ORDER BY rank
                        LIMIT ?
                    """, (fts_query, limit))
                else:
                    cursor.execute("SELECT title, markdown_content FROM chapters ORDER BY chapter_num, section_num LIMIT ?", (limit,))
            
            rows = cursor.fetchall()
            if not rows:
                # Fallback to all content
                cursor.execute("SELECT title, markdown_content FROM chapters ORDER BY chapter_num, section_num LIMIT ?", (limit,))
                rows = cursor.fetchall()

            context_parts = []
            for r_title, r_content in rows:
                # Limit length to 3000 chars per section
                truncated_content = r_content[:3000] + ("..." if len(r_content) > 3000 else "")
                context_parts.append(f"### Relevant Theory ({r_title})\n{truncated_content}")

            return "\n\n".join(context_parts)

    def export_complete_course_book(self) -> Path:
        """
        Combine all markdown files into one single readable Course Guidebook.
        """
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT chapter_num, section_num, title, markdown_content FROM chapters ORDER BY chapter_num, section_num")
            rows = cursor.fetchall()

        book_path = self.base_dir / "Elements_of_AI_Building_AI_Full_Course_Book.md"
        content = ["# Elements of AI: Building AI - Complete Course Handbook\n\nGenerated by Educationer PRO\n\n---\n\n"]
        
        for ch, sec, title, md_text in rows:
            content.append(f"\n\n# Chapter {ch} | Section {sec}: {title}\n\n")
            content.append(md_text)
            content.append("\n\n---\n")

        book_path.write_text("".join(content), encoding="utf-8")
        log_success(f"Generated Complete Course Book at: {book_path}")
        return book_path
