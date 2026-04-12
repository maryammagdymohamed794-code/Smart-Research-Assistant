
import sqlite3
import os
from src.config import Config

class DatabaseManager:
    """Handles all database operations."""
    
    def __init__(self):
        self.db_path = Config.DB_PATH
        self._initialize_db()
        
    def _initialize_db(self):
        """Creates tables if they don't exist."""
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            # Documents Table
            cursor.execute(\'\'\'
                CREATE TABLE IF NOT EXISTS documents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT,
                    author TEXT,
                    keywords TEXT,
                    language TEXT,
                    page_count INTEGER,
                    word_count INTEGER,
                    file_path TEXT,
                    category TEXT,
                    added_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            \'\'\')
            # Notes Table
            cursor.execute(\'\'\'
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    doc_id INTEGER,
                    content TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (doc_id) REFERENCES documents (id)
                )
            \'\'\')
            conn.commit()

    def add_document(self, doc_data: dict):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(\'\'\'
                INSERT INTO documents (title, author, keywords, language, page_count, word_count, file_path, category)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            \'\'\', (
                doc_data.get(\'title\'), doc_data.get(\'author\'), doc_data.get(\'keywords\'),
                doc_data.get(\'language\'), doc_data.get(\'page_count\'), doc_data.get(\'word_count\'),
                doc_data.get(\'file_path\'), doc_data.get(\'category\')
            ))
            conn.commit()

    def get_all_documents(self):
        with sqlite3.connect(self.db_path) as conn:
            cursor = conn.cursor()
            cursor.execute(\'SELECT * FROM documents\')
            return cursor.fetchall()
