import tkinter as tk
from tkinter import ttk
from datetime import datetime
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from config.settings import *

# SINIF ADI BURADA TAM OLARAK BÖYLE OLMALI: PlannerView
class PlannerView:
    def __init__(self, controller, parent):
        self.controller = controller
        self.main_frame = tk.Frame(parent, bg=COLOR_BG_MAIN)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self._setup_top_panel()
        self._setup_table_panel()
        self._setup_plot_panel()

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

        tk.Button(top_frame, text="GENERATE PLAN", bg=COLOR_ACCENT, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", padx=20, pady=4, command=self.controller.on_calculate).pack(side=tk.LEFT, padx=20)

    def _setup_table_panel(self):
        columns = ("star", "type", "min_time", "start", "end", "alt_start", "alt_min")
        self.tree = ttk.Treeview(self.main_frame, columns=columns, show="headings", height=8)
        
        headings = ["Target", "Event Type", "Time of Min (Local)", "Obs Start", "Obs End", "Alt Start (°)", "Alt Min (°)"]
        for col, head in zip(columns, headings):
            self.tree.heading(col, text=head)
            self.tree.column(col, width=120, anchor=tk.CENTER)
            
        self.tree.pack(fill=tk.X, pady=10)
        self.tree.bind("<<TreeviewSelect>>", self.controller.on_row_select)

    def _setup_plot_panel(self):
        self.plot_frame = tk.Frame(self.main_frame, bg=COLOR_BG_MAIN)
        self.plot_frame.pack(fill=tk.BOTH, expand=True)

        self.fig = Figure(figsize=(8, 3), facecolor=COLOR_CARD_BG)
        self.ax = self.fig.add_subplot(111, facecolor=COLOR_INPUT_BG)
        self.ax.tick_params(colors=COLOR_TEXT_SEC)
        for spine in self.ax.spines.values(): spine.set_color("#334155")
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.plot_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self.update_plot(0.0)

    def update_plot(self, current_phase):
        self.ax.clear()
        phases = [i/100.0 for i in range(101)]
        flux = [1.0 - 0.4*(1.0 if abs(p-0.0)<0.05 or abs(p-1.0)<0.05 else 0) - 0.2*(1.0 if abs(p-0.5)<0.05 else 0) for p in phases]
        
        self.ax.plot(phases, flux, color=COLOR_ACCENT, linewidth=2, label="Template Light Curve")
        self.ax.axvline(x=current_phase, color=COLOR_DANGER, linestyle="--", linewidth=2, label="Current Phase")
        self.ax.set_title(f"Live Phase Indicator: {current_phase:.3f}", color=COLOR_TEXT_MAIN, fontweight="bold", pad=10)
        self.ax.grid(True, color="#1e293b", alpha=0.5)
        
        legend = self.ax.legend(loc="upper right", facecolor=COLOR_CARD_BG, edgecolor="#334155")
        for text in legend.get_texts(): text.set_color(COLOR_TEXT_MAIN)
        self.canvas.draw()