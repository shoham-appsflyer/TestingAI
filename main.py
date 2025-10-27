import logging
import tkinter as tk
from tkinter import scrolledtext, ttk

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class AnimalExhibitApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Endangered & Extinct Animals")
        self.root.geometry("900x700")
        self.setup_ui()
        logger.info("Application initialized")

    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        title_label = ttk.Label(
            main_frame, 
            text="Endangered & Extinct Animals", 
            font=("Arial", 24, "bold")
        )
        title_label.grid(row=0, column=0, pady=10)
        
        filter_frame = ttk.Frame(main_frame)
        filter_frame.grid(row=1, column=0, pady=10)
        
        ttk.Label(filter_frame, text="Filter:").pack(side=tk.LEFT, padx=5)
        
        self.filter_var = tk.StringVar(value="All")
        filter_options = ["All", "Critically Endangered", "Endangered", "Extinct"]
        filter_dropdown = ttk.Combobox(
            filter_frame, 
            textvariable=self.filter_var, 
            values=filter_options,
            state="readonly"
        )
        filter_dropdown.pack(side=tk.LEFT, padx=5)
        filter_dropdown.bind("<<ComboboxSelected>>", self.apply_filter)
        
        search_frame = ttk.Frame(main_frame)
        search_frame.grid(row=2, column=0, pady=10)
        
        ttk.Label(search_frame, text="Search:").pack(side=tk.LEFT, padx=5)
        self.search_var = tk.StringVar()
        self.search_var.trace("w", self.apply_search)
        search_entry = ttk.Entry(search_frame, textvariable=self.search_var, width=40)
        search_entry.pack(side=tk.LEFT, padx=5)
        
        canvas_frame = ttk.Frame(main_frame)
        canvas_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.canvas = tk.Canvas(canvas_frame, bg="white")
        scrollbar = ttk.Scrollbar(canvas_frame, orient="vertical", command=self.canvas.yview)
        
        self.scrollable_frame = ttk.Frame(self.canvas)
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )
        
        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=scrollbar.set)
        
        self.canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(3, weight=1)
        
        logger.info("UI setup completed")

    def apply_filter(self, event=None):
        filter_value = self.filter_var.get()
        logger.info(f"Filter applied: {filter_value}")

    def apply_search(self, *args):
        search_term = self.search_var.get()
        logger.debug(f"Search term: {search_term}")


def main():
    root = tk.Tk()
    app = AnimalExhibitApp(root)
    logger.info("Starting application main loop")
    root.mainloop()


if __name__ == "__main__":
    main()

