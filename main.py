import io
import logging
import random
import tkinter as tk
from tkinter import scrolledtext, ttk
from urllib.request import Request, urlopen

from animals_data import ENDANGERED_ANIMALS, EXTINCT_ANIMALS
from PIL import Image, ImageDraw, ImageTk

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
        self.all_animals = ENDANGERED_ANIMALS + EXTINCT_ANIMALS
        self.displayed_animals = []
        self.animal_colors = self.generate_random_colors()
        self.setup_ui()
        self.display_animals()
        logger.info("Application initialized with animal data loaded")

    def generate_random_colors(self):
        colors = {}
        for animal in self.all_animals:
            r = random.randint(100, 255)
            g = random.randint(100, 255)
            b = random.randint(100, 255)
            colors[animal["name"]] = f"#{r:02x}{g:02x}{b:02x}"
        logger.info(f"Generated random colors for {len(colors)} animals")
        return colors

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
        
        shuffle_button = ttk.Button(search_frame, text="Shuffle", command=self.shuffle_animals)
        shuffle_button.pack(side=tk.LEFT, padx=5)
        
        canvas_frame = ttk.Frame(main_frame)
        canvas_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.canvas = tk.Canvas(canvas_frame, bg="#f0f0f0")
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

    def create_placeholder_image(self, animal_name, width=200, height=150):
        color = self.animal_colors.get(animal_name, "#cccccc")
        image = Image.new("RGB", (width, height), color)
        draw = ImageDraw.Draw(image)
        
        text = animal_name[:15] + "..." if len(animal_name) > 15 else animal_name
        text_bbox = draw.textbbox((0, 0), text)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        text_x = (width - text_width) // 2
        text_y = (height - text_height) // 2
        
        draw.text((text_x, text_y), text, fill="white")
        
        return ImageTk.PhotoImage(image)

    def display_animals(self):
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        animals_to_show = self.get_filtered_animals()
        self.displayed_animals = animals_to_show
        
        logger.info(f"Displaying {len(animals_to_show)} animals")
        
        for idx, animal in enumerate(animals_to_show):
            self.create_animal_card(animal, idx)

    def create_animal_card(self, animal, index):
        card_frame = ttk.Frame(self.scrollable_frame, relief="raised", borderwidth=2)
        card_frame.grid(row=index, column=0, padx=10, pady=10, sticky="ew")
        
        content_frame = ttk.Frame(card_frame)
        content_frame.pack(padx=10, pady=10, fill="x")
        
        image_label = tk.Label(content_frame)
        placeholder_img = self.create_placeholder_image(animal["name"])
        image_label.image = placeholder_img
        image_label.config(image=placeholder_img)
        image_label.pack(side=tk.LEFT, padx=(0, 15))
        
        info_frame = ttk.Frame(content_frame)
        info_frame.pack(side=tk.LEFT, fill="both", expand=True)
        
        name_label = ttk.Label(
            info_frame, 
            text=animal["name"], 
            font=("Arial", 16, "bold")
        )
        name_label.pack(anchor="w")
        
        status_color = "#d9534f" if animal["status"] == "Extinct" else "#f0ad4e"
        status_label = ttk.Label(
            info_frame, 
            text=f"Status: {animal['status']}", 
            font=("Arial", 12, "bold"),
            foreground=status_color
        )
        status_label.pack(anchor="w", pady=(5, 0))
        
        scientific_label = ttk.Label(
            info_frame, 
            text=f"Scientific: {animal['scientific_name']}", 
            font=("Arial", 10, "italic")
        )
        scientific_label.pack(anchor="w", pady=(5, 0))
        
        if "population" in animal:
            pop_label = ttk.Label(
                info_frame, 
                text=f"Population: {animal['population']}"
            )
            pop_label.pack(anchor="w", pady=(3, 0))
        
        if "last_seen" in animal:
            last_seen_label = ttk.Label(
                info_frame, 
                text=f"Last Seen: {animal['last_seen']}"
            )
            last_seen_label.pack(anchor="w", pady=(3, 0))
        
        habitat_label = ttk.Label(
            info_frame, 
            text=f"Habitat: {animal['habitat']}"
        )
        habitat_label.pack(anchor="w", pady=(3, 0))
        
        if "threats" in animal:
            threats_label = ttk.Label(
                info_frame, 
                text=f"Threats: {animal['threats']}",
                wraplength=500
            )
            threats_label.pack(anchor="w", pady=(3, 0))
        
        if "extinction_cause" in animal:
            cause_label = ttk.Label(
                info_frame, 
                text=f"Extinction Cause: {animal['extinction_cause']}",
                wraplength=500
            )
            cause_label.pack(anchor="w", pady=(3, 0))

    def get_filtered_animals(self):
        filter_value = self.filter_var.get()
        search_term = self.search_var.get().lower()
        
        filtered = self.all_animals
        
        if filter_value != "All":
            filtered = [a for a in filtered if a["status"] == filter_value]
            logger.debug(f"Filtered to {len(filtered)} animals with status: {filter_value}")
        
        if search_term:
            filtered = [
                a for a in filtered 
                if search_term in a["name"].lower() 
                or search_term in a["scientific_name"].lower()
            ]
            logger.debug(f"Search filtered to {len(filtered)} animals matching: {search_term}")
        
        return filtered

    def apply_filter(self, event=None):
        filter_value = self.filter_var.get()
        logger.info(f"Filter applied: {filter_value}")
        self.display_animals()

    def apply_search(self, *args):
        search_term = self.search_var.get()
        logger.debug(f"Search term: {search_term}")
        self.display_animals()

    def shuffle_animals(self):
        random.shuffle(self.all_animals)
        logger.info("Animals shuffled randomly")
        self.display_animals()


def main():
    root = tk.Tk()
    app = AnimalExhibitApp(root)
    logger.info("Starting application main loop")
    root.mainloop()


if __name__ == "__main__":
    main()

