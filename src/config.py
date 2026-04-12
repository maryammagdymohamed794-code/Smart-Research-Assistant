
import os

class Config:
    """Application configuration."""
    APP_NAME = "Smart Research Assistant"
    VERSION = "1.0.0"
    THEME = "dark"
    COLOR_THEME = "blue"
    
    # Paths
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    DB_PATH = os.path.join(BASE_DIR, "database", "research.db")
    DOCS_DIR = os.path.join(BASE_DIR, "documents")
    EXPORTS_DIR = os.path.join(BASE_DIR, "exports")
    
    # Supported Formats
    SUPPORTED_EXTENSIONS = [\'.pdf\', \'.docx\', \'.txt\', \'.csv\', \'.xlsx\']
    
    # Research Categories
    CATEGORIES = [
        "Artificial Intelligence", "Machine Learning", "Data Science",
        "Natural Language Processing", "Translation", "Arabic Language",
        "Oriental Languages", "General Research"
    ]
