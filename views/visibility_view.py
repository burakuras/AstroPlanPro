import tkinter as tk
from tkinter import ttk
from datetime import datetime
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from config.settings import COLOR_BG_MAIN, COLOR_CARD_BG, COLOR_TEXT_MAIN, COLOR_ACCENT

class VisibilityView:
    def __init__(self, controller, parent):
        self.controller = controller
        self.main_frame = tk.Frame(parent, bg=COLOR_BG_MAIN)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self._setup_top_panel()
        self._setup_plot_panel()

    def _setup_top_panel(self):
        top_frame = tk.Frame(self.main_frame, bg=COLOR_CARD_BG, pady=10, padx=10)
        top_frame.pack(fill=tk.X, pady=(0, 10))

        tk.Label(top_frame, text="Select Project:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT, padx=5)
        self.combo_project = ttk.Combobox(top_frame, state="readonly", width=25)
        self.combo_project.pack(side=tk.LEFT, padx=5)

        tk.Label(top_frame, text="Date (YYYY-MM-DD):", bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT, padx=(20, 5))
        self.entry_date = tk.Entry(top_frame, bg="#2d2d2d", fg="white", insertbackground="white")
        self.entry_date.pack(side=tk.LEFT, padx=5)
        
        # Bugünü otomatik olarak yazdırıyoruz
        bugun = datetime.now().strftime("%Y-%m-%d")
        self.entry_date.insert(0, bugun)

        tk.Button(top_frame, text="Plot Nightly Visibility", bg=COLOR_ACCENT, fg="black", font=("Segoe UI", 9, "bold"), 
                  command=self.controller.on_plot).pack(side=tk.LEFT, padx=20)

    def _setup_plot_panel(self):
        self.plot_frame = tk.Frame(self.main_frame, bg=COLOR_BG_MAIN)
        self.plot_frame.pack(fill=tk.BOTH, expand=True)

        self.fig = Figure(figsize=(10, 5), facecolor=COLOR_CARD_BG)
        self.ax = self.fig.add_subplot(111, facecolor="#0a0a0a")
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.plot_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
        self._format_plot()

    def _format_plot(self):
        self.ax.tick_params(colors="white")
        for spine in self.ax.spines.values(): spine.set_color("gray")
        self.ax.set_ylabel("Altitude (Degrees)", color="white")
        self.ax.set_ylim(-10, 90)
        self.ax.axhline(30, color="#00ff00", linestyle="--", linewidth=1.5, alpha=0.7, label="30° Limit")
        self.ax.axhline(0, color="#ff4444", linestyle="-", linewidth=2, label="Horizon")
        self.ax.grid(True, alpha=0.2)

    def draw_plot(self, time_labels, alt_data_dict):
        self.ax.clear()
        self._format_plot()
        
        colors = ["#ff9999", "#99ccff", "#ffcc99", "#c299ff", "#99ffcc", "#ffff99"]
        c_idx = 0
        
        for star_name, alts in alt_data_dict.items():
            self.ax.plot(time_labels, alts, label=star_name, color=colors[c_idx % len(colors)], linewidth=2)
            c_idx += 1
            
        self.ax.set_xticks(range(len(time_labels)))
        self.ax.set_xticklabels(time_labels, rotation=45, ha="right", fontsize=8)
        self.ax.legend(loc="upper right", facecolor="#1a1a1a", edgecolor="gray", labelcolor="white", fontsize=8)
        
        self.fig.tight_layout()
        self.canvas.draw()