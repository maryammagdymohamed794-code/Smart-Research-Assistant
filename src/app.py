
import customtkinter as ctk
from src.config import Config
from src.db_manager import DatabaseManager
from src.doc_processor import DocumentProcessor
import logging

logging.basicConfig(level=logging.INFO)

class ResearchApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title(f"{Config.APP_NAME} v{Config.VERSION}")
        self.geometry("1200x800")
        ctk.set_appearance_mode(Config.THEME)
        
        # Initialize components
        self.db = DatabaseManager()
        self.processor = DocumentProcessor()
        
        # Layout
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Sidebar
        self.sidebar = ctk.CTkFrame(self, width=240, corner_radius=0)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        
        self.label_logo = ctk.CTkLabel(self.sidebar, text="Smart Research", font=ctk.CTkFont(size=22, weight="bold"))
        self.label_logo.pack(pady=30)
        
        self.btn_library = ctk.CTkButton(self.sidebar, text="Library", command=self.show_library)
        self.btn_library.pack(pady=10, padx=20)
        
        self.btn_stats = ctk.CTkButton(self.sidebar, text="Statistics", command=self.show_stats)
        self.btn_stats.pack(pady=10, padx=20)
        
        self.btn_notes = ctk.CTkButton(self.sidebar, text="Notes", command=self.show_notes)
        self.btn_notes.pack(pady=10, padx=20)
        
        # Main Frame
        self.main_frame = ctk.CTkFrame(self, corner_radius=15)
        self.main_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        
        self.show_library()
        
    def clear_main_frame(self):
        for widget in self.main_frame.winfo_children():
            widget.destroy()
            
    def show_library(self):
        self.clear_main_frame()
        title = ctk.CTkLabel(self.main_frame, text="Research Library", font=ctk.CTkFont(size=26, weight="bold"))
        title.pack(pady=20)
        
        # Search Bar
        search_frame = ctk.CTkFrame(self.main_frame)
        search_frame.pack(fill="x", padx=30, pady=10)
        
        self.entry_search = ctk.CTkEntry(search_frame, placeholder_text="Search by title, author, or keyword...")
        self.entry_search.pack(side="left", fill="x", expand=True, padx=(0, 10))
        
        btn_add = ctk.CTkButton(search_frame, text="+ Add Document", width=140)
        btn_add.pack(side="right")
        
        # Document List Placeholder
        scroll_frame = ctk.CTkScrollableFrame(self.main_frame, width=900, height=500)
        scroll_frame.pack(padx=30, pady=20, fill="both", expand=True)
        
        docs = self.db.get_all_documents()
        if not docs:
            ctk.CTkLabel(scroll_frame, text="No documents found. Start by adding some!").pack(pady=50)
        else:
            for doc in docs:
                card = ctk.CTkFrame(scroll_frame)
                card.pack(fill="x", pady=5)
                ctk.CTkLabel(card, text=f"{doc[1]} - {doc[2]}", padx=20, pady=10).pack(side="left")
                ctk.CTkButton(card, text="Open", width=80).pack(side="right", padx=10)

    def show_stats(self):
        self.clear_main_frame()
        ctk.CTkLabel(self.main_frame, text="Research Analytics", font=ctk.CTkFont(size=26, weight="bold")).pack(pady=20)
        
    def show_notes(self):
        self.clear_main_frame()
        ctk.CTkLabel(self.main_frame, text="Research Notes", font=ctk.CTkFont(size=26, weight="bold")).pack(pady=20)

if __name__ == "__main__":
    app = ResearchApp()
    app.mainloop()
