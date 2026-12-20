import tkinter as tk
from tkinter import ttk
from datetime import datetime
from config.settings import *

class QuadratureView:
    def __init__(self, controller, parent):
        self.controller = controller
        self.main_frame = tk.Frame(parent, bg=COLOR_BG_MAIN)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self._setup_top_panel()
        self._setup_table_panel()

    def _setup_top_panel(self):
        top_frame = tk.Frame(self.main_frame, bg=COLOR_CARD_BG, pady=15, padx=20)
        top_frame.pack(fill=tk.X, pady=(0, 10))

        tk.Label(top_frame, text="Project:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN, font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=5)
        self.combo_project = ttk.Combobox(top_frame, state="readonly", width=25, font=("Segoe UI", 10))
        self.combo_project.pack(side=tk.LEFT, padx=10)
        self.combo_project.bind("<<ComboboxSelected>>", self.controller.on_project_select)

        tk.Label(top_frame, text="Date (YYYY-MM-DD):", bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN, font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=(20, 5))
        self.entry_date = tk.Entry(top_frame, bg=COLOR_INPUT_BG, fg="white", insertbackground="white", font=("Segoe UI", 10), relief="flat", highlightthickness=1, highlightbackground=COLOR_BG_MAIN)
        self.entry_date.pack(side=tk.LEFT, padx=10, ipady=3)
        self.entry_date.insert(0, datetime.now().strftime("%Y-%m-%d"))

        # BUTON RENGİ SABİTLENDİ
        tk.Button(top_frame, text="FIND QUADRATURES", bg=COLOR_ACCENT, fg="white", font=("Segoe UI", 9, "bold"), 
                  relief="flat", cursor="hand2", padx=20, pady=4, command=self.controller.on_calculate).pack(side=tk.LEFT, padx=20)

    def _setup_table_panel(self):
        columns = ("star", "type", "quad_time", "start", "end", "alt_start", "alt_quad")
        self.tree = ttk.Treeview(self.main_frame, columns=columns, show="headings", height=20)
        
        headings = ["Target", "Quad Type", "Time (Local)", "Obs Start", "Obs End", "Alt Start (°)", "Alt Quad (°)"]
        for col, head in zip(columns, headings):
            self.tree.heading(col, text=head)
            self.tree.column(col, width=120, anchor=tk.CENTER)
            
        self.tree.pack(fill=tk.BOTH, expand=True, pady=10)