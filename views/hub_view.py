import tkinter as tk
from views.base_window import BaseWindow
from config.settings import (
    COLOR_BG_MAIN, COLOR_CARD_BG, COLOR_ACCENT, 
    COLOR_TEXT_MAIN, COLOR_TEXT_SEC, LOCATION_NAME
)

class HubWindow(tk.Tk, BaseWindow):
    def __init__(self, on_open_planner, on_open_visibility, on_open_eclipse):
        super().__init__()
        self.setup_base_properties("Eclipsing Binary Observer Hub", "900x650")
        
        self.on_open_planner = on_open_planner
        self.on_open_visibility = on_open_visibility
        self.on_open_eclipse = on_open_eclipse
        
        self.create_layout()

    def create_layout(self):
        header = tk.Frame(self, bg=COLOR_BG_MAIN, height=120)
        header.pack(fill=tk.X, pady=(30, 20), padx=40)
        
        tk.Label(header, text="ECLIPSING BINARY", font=("Segoe UI", 32, "bold"), bg=COLOR_BG_MAIN, fg=COLOR_TEXT_MAIN).pack()
        tk.Label(header, text="OBSERVATION HUB", font=("Segoe UI", 28, "bold"), bg=COLOR_BG_MAIN, fg=COLOR_ACCENT).pack()
        tk.Label(header, text=LOCATION_NAME, font=("Segoe UI", 11), bg=COLOR_BG_MAIN, fg=COLOR_TEXT_SEC).pack(pady=(10,0))

        btn_container = tk.Frame(self, bg=COLOR_BG_MAIN)
        btn_container.pack(expand=True, fill=tk.BOTH, padx=80, pady=40)

        buttons = [
            ("📅 DAILY PLANNER", "Plan your nightly observations", self.on_open_planner),
            ("📊 YEARLY VISIBILITY", "Analyze yearly observability", self.on_open_visibility),
            ("🌟 ECLIPSE CALCULATOR", "Calculate eclipse times", self.on_open_eclipse)
        ]

        for title, desc, cmd in buttons:
            self.create_hub_button(btn_container, title, desc, cmd)

        footer = tk.Frame(self, bg=COLOR_BG_MAIN)
        footer.pack(side=tk.BOTTOM, fill=tk.X, pady=10)
        tk.Label(footer, text="Code by Burak Uras", font=("Segoe UI", 9, "italic"), bg=COLOR_BG_MAIN, fg=COLOR_TEXT_SEC).pack(side=tk.RIGHT, padx=30)

    def create_hub_button(self, parent, title, desc, command):
        btn_frame = tk.Frame(parent, bg=COLOR_CARD_BG, highlightbackground=COLOR_ACCENT, highlightthickness=2)
        btn_frame.pack(fill=tk.X, pady=15)
        
        btn = tk.Button(btn_frame, text=title, font=("Segoe UI", 16, "bold"),
                        bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN,
                        activebackground=COLOR_ACCENT, activeforeground="#000000",
                        bd=0, cursor="hand2", command=command, pady=20)
        btn.pack(fill=tk.BOTH, expand=True)
        
        tk.Label(btn_frame, text=desc, font=("Segoe UI", 10), bg=COLOR_CARD_BG, fg=COLOR_TEXT_SEC).pack(pady=(0, 15))