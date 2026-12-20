import tkinter as tk
from tkinter import ttk
from datetime import datetime
from config.settings import COLOR_BG_MAIN, COLOR_CARD_BG, COLOR_TEXT_MAIN, COLOR_ACCENT

class HourlyPlannerView:
    def __init__(self, controller, parent):
        self.controller = controller
        self.main_frame = tk.Frame(parent, bg=COLOR_BG_MAIN)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self._setup_top_panel()
        self._setup_table_panel()

    def _setup_top_panel(self):
        top_frame = tk.Frame(self.main_frame, bg=COLOR_CARD_BG, pady=15, padx=15)
        top_frame.pack(fill=tk.X, pady=(0, 15))

        tk.Label(top_frame, text="Select Project:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT, padx=5)
        self.combo_project = ttk.Combobox(top_frame, state="readonly", width=30)
        self.combo_project.pack(side=tk.LEFT, padx=5)
        self.combo_project.bind("<<ComboboxSelected>>", self.controller.on_project_select)

        tk.Label(top_frame, text="Date (YYYY-MM-DD):", bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT, padx=(20, 5))
        self.entry_date = tk.Entry(top_frame, bg="#2d2d2d", fg="white", insertbackground="white")
        self.entry_date.pack(side=tk.LEFT, padx=5)
        
        bugun = datetime.now().strftime("%Y-%m-%d")
        self.entry_date.insert(0, bugun)

        tk.Button(top_frame, text="Generate Hourly Log", bg=COLOR_ACCENT, fg="black", font=("Segoe UI", 9, "bold"), 
                  command=self.controller.on_calculate).pack(side=tk.LEFT, padx=20)

    def _setup_table_panel(self):
        columns = ("time", "star", "phase", "alt", "status")
        self.tree = ttk.Treeview(self.main_frame, columns=columns, show="headings", height=20)
        
        headings = ["Time (Local)", "Star Name", "Phase", "Altitude (°)", "Status"]
        widths = [120, 150, 100, 100, 200]
        
        for col, head, width in zip(columns, headings, widths):
            self.tree.heading(col, text=head)
            self.tree.column(col, width=width, anchor=tk.CENTER)
            
        self.tree.pack(fill=tk.BOTH, expand=True)