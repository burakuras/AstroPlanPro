import tkinter as tk
from tkinter import ttk
from config.settings import *

class ProjectManagerView:
    def __init__(self, controller, parent):
        self.controller = controller
        self.main_frame = tk.Frame(parent, bg=COLOR_BG_MAIN)
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        self._setup_project_panel()
        self._setup_form_panel()
        self._setup_list_panel()

    def _setup_project_panel(self):
        frame = tk.Frame(self.main_frame, bg=COLOR_CARD_BG, pady=15, padx=20)
        frame.pack(fill=tk.X, pady=(0, 10))

        tk.Label(frame, text="Select Project:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN, font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=5)
        self.combo_project = ttk.Combobox(frame, state="readonly", width=30, font=("Segoe UI", 10))
        self.combo_project.pack(side=tk.LEFT, padx=10)
        self.combo_project.bind("<<ComboboxSelected>>", self.controller.on_project_select)

        tk.Frame(frame, width=2, bg=COLOR_BG_MAIN).pack(side=tk.LEFT, fill=tk.Y, padx=20) # Ayırıcı Çizgi

        tk.Label(frame, text="New Project:", bg=COLOR_CARD_BG, fg=COLOR_TEXT_MAIN, font=("Segoe UI", 10, "bold")).pack(side=tk.LEFT, padx=5)
        self.entry_new_proj = tk.Entry(frame, bg=COLOR_INPUT_BG, fg="white", insertbackground="white", font=("Segoe UI", 10), relief="flat", highlightthickness=1, highlightbackground=COLOR_BG_MAIN)
        self.entry_new_proj.pack(side=tk.LEFT, padx=10, ipady=3)
        
        tk.Button(frame, text="CREATE", bg=COLOR_SUCCESS, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", padx=15, command=self.controller.on_create_project).pack(side=tk.LEFT, padx=5)

    def _setup_form_panel(self):
        frame = tk.Frame(self.main_frame, bg=COLOR_CARD_BG, pady=20, padx=20)
        frame.pack(fill=tk.X, pady=(0, 10))

        labels = ["Star Name:", "RA (deg):", "Dec (deg):", "Epoch (HJD):", "Period (d):"]
        self.entries = {}
        for i, text in enumerate(labels):
            tk.Label(frame, text=text, bg=COLOR_CARD_BG, fg=COLOR_TEXT_SEC, font=("Segoe UI", 9, "bold")).grid(row=0, column=i, padx=10, pady=(0,5), sticky="w")
            ent = tk.Entry(frame, bg=COLOR_INPUT_BG, fg="white", insertbackground="white", width=16, font=("Segoe UI", 10), relief="flat", highlightthickness=1, highlightbackground=COLOR_BG_MAIN)
            ent.grid(row=1, column=i, padx=10, ipady=4)
            self.entries[text] = ent

        btn_frame = tk.Frame(frame, bg=COLOR_CARD_BG)
        btn_frame.grid(row=2, column=0, columnspan=5, pady=(20, 0), sticky="w", padx=10)
        
        self.btn_simbad = tk.Button(btn_frame, text="Fetch Coordinates (Simbad)", bg="#334155", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", padx=15, pady=5, command=self.controller.on_fetch_simbad)
        self.btn_simbad.pack(side=tk.LEFT, padx=(0, 10))
        
        self.btn_vsx = tk.Button(btn_frame, text="Fetch Ep/Per (VSX)", bg="#334155", fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", padx=15, pady=5, command=self.controller.on_fetch_vsx)
        self.btn_vsx.pack(side=tk.LEFT, padx=10)
        
        tk.Button(btn_frame, text="ADD / UPDATE STAR", bg=COLOR_ACCENT, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", padx=20, pady=5, command=self.controller.on_add_star).pack(side=tk.RIGHT, padx=(40, 0))

    def _setup_list_panel(self):
        list_frame = tk.Frame(self.main_frame, bg=COLOR_BG_MAIN)
        list_frame.pack(fill=tk.BOTH, expand=True)
        
        columns = ("name", "ra", "dec", "epoch", "period")
        self.tree = ttk.Treeview(list_frame, columns=columns, show="headings", height=10)
        
        for col, head in zip(columns, ["Target Name", "R.A. (deg)", "Declination (deg)", "Epoch (HJD)", "Period (days)"]):
            self.tree.heading(col, text=head)
            self.tree.column(col, width=150, anchor=tk.CENTER)
            
        self.tree.pack(fill=tk.BOTH, expand=True, pady=(0, 10))
        
        tk.Button(list_frame, text="Delete Selected", bg=COLOR_DANGER, fg="white", font=("Segoe UI", 9, "bold"), relief="flat", cursor="hand2", padx=15, pady=5, command=self.controller.on_delete_star).pack(anchor=tk.E)