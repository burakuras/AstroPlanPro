import tkinter as tk
from tkinter import ttk
from datetime import datetime, timedelta
from views.base_window import BaseModalWindow
from config.settings import COLOR_BG_MAIN, COLOR_CARD_BG, COLOR_INPUT_BG, COLOR_ACCENT, COLOR_TEXT_MAIN, COLOR_TEXT_SEC, TAG_COLORS_ECLIPSE

class EclipseView(BaseModalWindow):
    def __init__(self, controller, star_names):
        super().__init__("Eclipse Time Calculator", "1200x800")
        self.controller = controller
        self.star_names = star_names
        self.phase_checks = {}
        self.create_layout()
        self.apply_treeview_tags()

    def create_layout(self):
        header = tk.Frame(self, bg=COLOR_BG_MAIN)
        header.pack(fill=tk.X, pady=20, padx=30)
        tk.Label(header, text="ECLIPSE TIME CALCULATOR", font=("Segoe UI", 24, "bold"), bg=COLOR_BG_MAIN, fg=COLOR_TEXT_MAIN).pack()

        control_card = ttk.Frame(self, style="Card.TFrame", padding=20)
        control_card.pack(fill=tk.X, padx=30, pady=(0, 20))
        control_frame = tk.Frame(control_card, bg=COLOR_CARD_BG)
        control_frame.pack(fill=tk.X)
        
        left_ctrl = tk.Frame(control_frame, bg=COLOR_CARD_BG)
        left_ctrl.pack(side=tk.LEFT, padx=20, pady=15)
        
        tk.Label(left_ctrl, text="Select Star:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_SEC, font=("Segoe UI", 10, "bold")).grid(row=0, column=0, sticky="w", pady=5)
        self.star_var = tk.StringVar()
        self.star_combo = ttk.Combobox(left_ctrl, textvariable=self.star_var, values=self.star_names, width=20, state="readonly", font=("Segoe UI", 10))
        self.star_combo.grid(row=0, column=1, padx=10, pady=5)
        if self.star_names:
            self.star_combo.current(0)
        
        tk.Label(left_ctrl, text="Start Date:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_SEC, font=("Segoe UI", 10, "bold")).grid(row=1, column=0, sticky="w", pady=5)
        self.start_date_var = tk.StringVar(value=datetime.now().strftime("%Y-%m-%d"))
        ttk.Entry(left_ctrl, textvariable=self.start_date_var, width=22, style="Modern.TEntry", font=("Segoe UI", 10)).grid(row=1, column=1, padx=10, pady=5)
        
        tk.Label(left_ctrl, text="End Date:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_SEC, font=("Segoe UI", 10, "bold")).grid(row=2, column=0, sticky="w", pady=5)
        end_default = (datetime.now() + timedelta(days=60)).strftime("%Y-%m-%d")
        self.end_date_var = tk.StringVar(value=end_default)
        ttk.Entry(left_ctrl, textvariable=self.end_date_var, width=22, style="Modern.TEntry", font=("Segoe UI", 10)).grid(row=2, column=1, padx=10, pady=5)
        
        right_ctrl = tk.Frame(control_frame, bg=COLOR_CARD_BG)
        right_ctrl.pack(side=tk.LEFT, padx=20, pady=15)
        tk.Label(right_ctrl, text="Select Phases:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_SEC, font=("Segoe UI", 10, "bold")).grid(row=0, column=0, columnspan=2, sticky="w", pady=(5,10))
        
        phase_check_frame = tk.Frame(right_ctrl, bg=COLOR_CARD_BG)
        phase_check_frame.grid(row=1, column=0, columnspan=2, sticky="w", pady=5)
        
        phase_labels = [("0.00", "Primary Eclipse"), ("0.25", "Quadrature 1"), ("0.50", "Secondary Eclipse"), ("0.75", "Quadrature 2")]
        for i, (phase, label) in enumerate(phase_labels):
            var = tk.BooleanVar(value=(phase in ["0.00", "0.50"]))
            cb = tk.Checkbutton(phase_check_frame, text=f"{phase} ({label})", variable=var, bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN, selectcolor=COLOR_INPUT_BG, font=("Segoe UI", 9, "bold"), activebackground=COLOR_CARD_BG, activeforeground=COLOR_ACCENT)
            cb.grid(row=i//2, column=i%2, sticky="w", padx=10, pady=2)
            self.phase_checks[phase] = var
        
        tk.Label(right_ctrl, text="Phase Tolerance:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_SEC, font=("Segoe UI", 10, "bold")).grid(row=2, column=0, sticky="w", pady=(10,5))
        phase_tol_frame = tk.Frame(right_ctrl, bg=COLOR_CARD_BG)
        phase_tol_frame.grid(row=2, column=1, padx=10, pady=(10,5))
        tk.Label(phase_tol_frame, text="±", bg=COLOR_CARD_BG, fg=COLOR_TEXT_SEC, font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT)
        self.phase_var = tk.StringVar(value="0.05")
        ttk.Entry(phase_tol_frame, textvariable=self.phase_var, width=8, style="Modern.TEntry", font=("Segoe UI", 10)).pack(side=tk.LEFT, padx=5)
        
        tk.Label(right_ctrl, text="Min Altitude:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_SEC, font=("Segoe UI", 10, "bold")).grid(row=3, column=0, sticky="w", pady=5)
        self.alt_var = tk.StringVar(value="20")
        ttk.Entry(right_ctrl, textvariable=self.alt_var, width=22, style="Modern.TEntry", font=("Segoe UI", 10)).grid(row=3, column=1, padx=10, pady=5)
        
        ttk.Button(right_ctrl, text="CALCULATE ECLIPSES", command=self.controller.on_calculate_eclipses, style="Accent.TButton").grid(row=4, column=0, columnspan=2, pady=15)

        results_card = ttk.Frame(self, style="Card.TFrame", padding=20)
        results_card.pack(fill=tk.BOTH, expand=True, padx=30, pady=(0, 30))
        tk.Label(results_card, text="Eclipse Events", font=("Segoe UI", 14, "bold"), bg=COLOR_CARD_BG, fg=COLOR_ACCENT).pack(anchor="w", pady=(0, 10))
        
        tree_frame = tk.Frame(results_card, bg=COLOR_CARD_BG)
        tree_frame.pack(fill=tk.BOTH, expand=True)
        cols = ('date', 'time', 'phase', 'type', 'altitude')
        headers = ['Date', 'Local Time', 'Phase', 'Event Type', 'Altitude (°)']
        widths = [120, 100, 80, 180, 120]
        self.tree_results = ttk.Treeview(tree_frame, columns=cols, show='headings', height=20)
        for col, head, w in zip(cols, headers, widths):
            self.tree_results.heading(col, text=head, anchor="w")
            self.tree_results.column(col, width=w, anchor="w")
        
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree_results.yview, style="Vertical.TScrollbar")
        self.tree_results.configure(yscrollcommand=scrollbar.set)
        self.tree_results.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    def apply_treeview_tags(self):
        for phase_name, (tag, bg, fg) in TAG_COLORS_ECLIPSE.items():
            self.tree_results.tag_configure(tag, background=bg, foreground=fg)