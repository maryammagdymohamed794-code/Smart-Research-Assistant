# Smart Research Assistant 📚

## Overview
**Smart Research Assistant** is a professional desktop application designed for students, researchers, and AI specialists to organize their academic life. It provides a centralized hub for managing research papers, notes, and references with support for both Arabic and English documents.

Built with a focus on privacy and efficiency, it runs entirely locally, ensuring your research data remains secure.

## Key Features
-   **Multi-format Support**: Import and process PDF, DOCX, TXT, CSV, and Excel files.
-   **Automated Metadata Extraction**: Automatically identifies titles, authors, languages, and document statistics.
-   **Intelligent Library**: Organize documents into collections like *Artificial Intelligence*, *Arabic NLP*, or *Data Science*.
-   **Reference Manager**: Generate citations in APA, MLA, and Chicago formats.
-   **Markdown Notes**: Create and manage research notes for every document with full Markdown support.
-   **Analytics Dashboard**: Visualize your research growth, language distribution, and reading activity.
-   **Advanced Search**: Quickly find documents by keywords, topics, or authors.
-   **Modern UI**: Sleek, responsive interface with Dark and Light mode support.

## Technology Stack
-   **Python 3.12**
-   **CustomTkinter** (Modern Desktop GUI)
-   **SQLite** (Local Database Management)
-   **PyMuPDF & python-docx** (Document Processing)
-   **Pandas & Matplotlib** (Data Analysis & Visualization)
-   **NetworkX** (Research Relationship Mapping)

## Installation
1.  **Clone the repository**:
    ```bash
    git clone https://github.com/YOUR_USERNAME/Smart-Research-Assistant.git
    cd Smart-Research-Assistant
    ```
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Launch the app**:
    ```bash
    python -m src.app
    ```

## Folder Structure
```
Smart-Research-Assistant/
├── assets/             # Icons and visual assets
├── database/           # SQLite database files
├── documents/          # Managed research documents
├── exports/            # Generated reports and summaries
├── src/                # Source code
│   ├── app.py          # Main application entry point
│   ├── db_manager.py   # Database operations
│   ├── doc_processor.py # Document parsing logic
│   └── ...
└── README.md
```

## Future Roadmap
-   [ ] Integration with Zotero and Mendeley.
-   [ ] Local LLM integration for document summarization.
-   [ ] Cross-device synchronization.
-   [ ] Optical Character Recognition (OCR) for scanned PDFs.

## License
Distributed under the MIT License. See `LICENSE` for more information.
