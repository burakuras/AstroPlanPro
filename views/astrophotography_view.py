import tkinter as tk
from tkinter import ttk
from datetime import datetime
from config.settings import *

class AstrophotographyView:
    def __init__(self, controller, parent):
        self.controller = controller
        self.main_frame = tk.Frame(parent, bg=COLOR_BG_MAIN)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self._setup_top_panel()
        self._setup_info_panel()
        self._setup_table_panel()

    def _setup_top_panel(self):
        top_frame = tk.Frame(self.main_frame, bg=COLOR_CARD_BG, pady=15, padx=20)
        top_frame.pack(fill=tk.X, pady=(0, 10))

        tk.Label(top_frame, text="Date (YYYY-MM-DD):", bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN, font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=5)
        self.entry_date = tk.Entry(top_frame, bg=COLOR_INPUT_BG, fg="white", insertbackground="white", font=("Segoe UI", 10), relief="flat", highlightthickness=1, highlightbackground=COLOR_BG_MAIN)
        self.entry_date.pack(side=tk.LEFT, padx=10, ipady=3)
        self.entry_date.insert(0, datetime.now().strftime("%Y-%m-%d"))

        tk.Button(top_frame, text="SCAN FOR TARGETS", bg=COLOR_ACCENT, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", padx=20, pady=4, command=self.controller.on_find_targets).pack(side=tk.LEFT, padx=20)

    def _setup_info_panel(self):
        info_frame = tk.Frame(self.main_frame, bg="#022c22", pady=10, padx=10) # Koyu zümrüt bg
        info_frame.pack(fill=tk.X, pady=(0, 15))
        
        info_text = "🔭 Active Constraints: Field of View = 17' x 13' | Max Declination = +72° | Max Magnitude = 11.0"
        tk.Label(info_frame, text=info_text, bg="#022c22", fg="#34d399", font=("Segoe UI", 10, "italic", "bold")).pack()

    def _setup_table_panel(self):
        columns = ("name", "type", "mag", "size", "max_alt", "best_time")
        self.tree = ttk.Treeview(self.main_frame, columns=columns, show="headings", height=15)
        
        headings = ["Target Name", "Object Type", "Magnitude", "Size (FOV)", "Max Altitude (°)", "Optimal Time (Local)"]
        widths = [200, 150, 100, 120, 120, 150]
        
        for col, head, width in zip(columns, headings, widths):
            self.tree.heading(col, text=head)
            self.tree.column(col, width=width, anchor=tk.CENTER)
            
        self.tree.pack(fill=tk.BOTH, expand=True)