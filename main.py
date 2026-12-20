import tkinter as tk
from tkinter import ttk
from config.settings import *
from services.database_service import DatabaseService
from controllers.project_manager_controller import ProjectManagerController
from controllers.hourly_planner_controller import HourlyPlannerController   
from controllers.planner_controller import PlannerController                
from controllers.quadrature_controller import QuadratureController
from controllers.visibility_controller import VisibilityController
from controllers.yearly_visibility_controller import YearlyVisibilityController
from controllers.astrophotography_controller import AstrophotographyController 

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Eclipsing Binary Observer - Kreiken Edition")
        self.geometry("1200x850")
        self.configure(bg=COLOR_BG_MAIN)
        
        self.db_service = DatabaseService()
        self._setup_global_styles()

        self.notebook = ttk.Notebook(self)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        self.create_tabs()
        
    def _setup_global_styles(self):
        style = ttk.Style()
        style.theme_use('default')
        # Tab stilleri
        style.configure("TNotebook", background=COLOR_BG_MAIN, borderwidth=0)
        style.configure("TNotebook.Tab", background=COLOR_CARD_BG, foreground=COLOR_TEXT_SEC, padding=[15, 8], font=('Segoe UI', 10, 'bold'), borderwidth=0)
        style.map("TNotebook.Tab", background=[("selected", COLOR_ACCENT)], foreground=[("selected", "#ffffff")])
        # Treeview stilleri
        style.configure("Treeview", background=COLOR_CARD_BG, foreground=COLOR_TEXT_MAIN, fieldbackground=COLOR_CARD_BG, borderwidth=0, rowheight=32)
        style.configure("Treeview.Heading", background=COLOR_BG_MAIN, foreground=COLOR_TEXT_SEC, font=("Segoe UI", 10, "bold"), borderwidth=0)

    def create_tabs(self):
        # Sekmeleri ekle
        tabs = [
            (" 📁 Projects ", ProjectManagerController),
            (" 🎯 Minima ", PlannerController),
            (" 🌗 Quadrature ", QuadratureController),
            (" ⏱️ Hourly ", HourlyPlannerController),
            (" 📊 Daily Vis ", VisibilityController),
            (" 📈 Yearly Vis ", YearlyVisibilityController),
            (" 🌌 Deep Sky ", AstrophotographyController)
        ]
        
        for name, controller_class in tabs:
            tab = tk.Frame(self.notebook, bg=COLOR_BG_MAIN)
            self.notebook.add(tab, text=name)
            controller_class(self.db_service, parent=tab)

if __name__ == "__main__":
    app = MainWindow()
    app.mainloop()