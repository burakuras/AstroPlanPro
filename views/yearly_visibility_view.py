import tkinter as tk
from tkinter import ttk
from datetime import datetime
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from config.settings import COLOR_BG_MAIN, COLOR_CARD_BG, COLOR_TEXT_MAIN, COLOR_ACCENT, LATITUDE, LONGITUDE

class YearlyVisibilityView:
    def __init__(self, controller, parent):
        self.controller = controller
        self.main_frame = tk.Frame(parent, bg=COLOR_BG_MAIN)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self._setup_top_panel()
        self._setup_plot_panel()

    def _setup_top_panel(self):
        top_frame = tk.Frame(self.main_frame, bg=COLOR_CARD_BG, pady=10, padx=10)
        top_frame.pack(fill=tk.X, pady=(0, 10))

        tk.Label(top_frame, text="Project:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT, padx=5)
        self.combo_project = ttk.Combobox(top_frame, state="readonly", width=20)
        self.combo_project.pack(side=tk.LEFT, padx=5)
        self.combo_project.bind("<<ComboboxSelected>>", self.controller.on_project_select)

        tk.Label(top_frame, text="Star:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT, padx=(15, 5))
        self.combo_star = ttk.Combobox(top_frame, state="readonly", width=20)
        self.combo_star.pack(side=tk.LEFT, padx=5)

        tk.Label(top_frame, text="Year:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN).pack(side=tk.LEFT, padx=(15, 5))
        self.entry_year = tk.Entry(top_frame, bg="#2d2d2d", fg="white", insertbackground="white", width=8)
        self.entry_year.pack(side=tk.LEFT, padx=5)
        
        # Sadece mevcut yılı otomatik olarak yazdırıyoruz
        mevcut_yil = datetime.now().strftime("%Y")
        self.entry_year.insert(0, mevcut_yil)

        tk.Button(top_frame, text="Plot Yearly (Midnight Alt)", bg=COLOR_ACCENT, fg="black", font=("Segoe UI", 9, "bold"), 
                  command=self.controller.on_plot).pack(side=tk.LEFT, padx=20)

    def _setup_plot_panel(self):
        self.plot_frame = tk.Frame(self.main_frame, bg=COLOR_BG_MAIN)
        self.plot_frame.pack(fill=tk.BOTH, expand=True)

        self.fig = Figure(figsize=(12, 6), facecolor=COLOR_CARD_BG)
        self.ax = self.fig.add_subplot(111, facecolor="#0a0a0a")
        
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.plot_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

    def draw_plot(self, day_of_year, altitudes_midnight, star_name, year):
        self.ax.clear()
        
        self.ax.plot(day_of_year, altitudes_midnight, color='#00bfff', linewidth=3, label='Altitude at Midnight')
        self.ax.axhline(y=30, color='#00ff00', linestyle='--', linewidth=2, alpha=0.9, label='30° limit')
        self.ax.axhline(y=0, color='#ff4444', linestyle='-', linewidth=2.5, alpha=0.9, label='Horizon')
        self.ax.fill_between(day_of_year, 0, altitudes_midnight, where=[a > 0 for a in altitudes_midnight], color='#1e3a5f', alpha=0.4, linewidth=0)
        
        self.ax.set_ylabel('Elevation [deg above horizon]', color='white', weight='bold')
        self.ax.set_xlim(0, 365)
        self.ax.set_ylim(-10, 90)
        self.ax.grid(True, alpha=0.25, linestyle=':', color='gray')
        
        self.ax.set_title(f"Optimum Observing Time - Year {year}\n{star_name}", color='white', weight='bold', pad=15)
        
        legend = self.ax.legend(loc='upper left', facecolor='#1a1a1a', edgecolor='gray')
        for text in legend.get_texts(): text.set_color('white')
        
        month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        days_in_month = [31, 28 if (year % 4 != 0 or (year % 100 == 0 and year % 400 != 0)) else 29, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        month_positions = [sum(days_in_month[:i]) + days_in_month[i]//2 for i in range(12)]
        
        self.ax.set_xticks(month_positions)
        self.ax.set_xticklabels(month_names, color='white', weight='bold')
        
        self.ax.tick_params(colors="white")
        for spine in self.ax.spines.values(): spine.set_color("gray")
        
        self.fig.tight_layout()
        self.canvas.draw()