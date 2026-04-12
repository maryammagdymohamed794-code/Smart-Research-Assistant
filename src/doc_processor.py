
import os
import fitz  # PyMuPDF
from docx import Document
import pandas as pd

class DocumentProcessor:
    """Extracts metadata and text from various document formats."""
    
    def process_file(self, file_path: str) -> dict:
        ext = os.path.splitext(file_path)[1].lower()
        if ext == \'.pdf\':
            return self._process_pdf(file_path)
        elif ext == \'.docx\':
            return self._process_docx(file_path)
        elif ext == \'.txt\':
            return self._process_txt(file_path)
        else:
            return {"title": os.path.basename(file_path), "error": "Unsupported format"}

    def _process_pdf(self, path: str) -> dict:
        doc = fitz.open(path)
        text = ""
        for page in doc:
            text += page.get_text()
        
        metadata = doc.metadata
        return {
            "title": metadata.get(\'title\') or os.path.basename(path),
            "author": metadata.get(\'author\') or "Unknown",
            "page_count": len(doc),
            "word_count": len(text.split()),
            "language": self._detect_language(text),
            "file_path": path
        }

    def _process_docx(self, path: str) -> dict:
        doc = Document(path)
        text = "\\n".join([para.text for para in doc.paragraphs])
        return {
            "title": os.path.basename(path),
            "author": "Unknown",
            "page_count": "N/A",
            "word_count": len(text.split()),
            "language": self._detect_language(text),
            "file_path": path
        }

    def _process_txt(self, path: str) -> dict:
        with open(path, \'r\', encoding=\'utf-8\') as f:
            text = f.read()
        return {
            "title": os.path.basename(path),
            "author": "Unknown",
            "page_count": 1,
            "word_count": len(text.split()),
            "language": self._detect_language(text),
            "file_path": path
        }

    def _detect_language(self, text: str) -> str:
        # Simple heuristic for demo
        arabic_chars = len([c for c in text if \'\\u0600\' <= c <= \'\\u06FF\'])
        if arabic_chars > len(text) * 0.1:
            return "Arabic"
        return "English"
