import tkinter as tk
from tkinter import messagebox
from views.hourly_planner_view import HourlyPlannerView
from services.astro_calc import AstroCalcService

class HourlyPlannerController:
    def __init__(self, db_service, parent):
        self.db_service = db_service
        self.view = HourlyPlannerView(self, parent)
        self.stars = []
        self._load_projects()
        
        self.view.combo_project.bind("<Button-1>", lambda e: self._load_projects())

    def _load_projects(self):
        files = self.db_service.get_project_files()
        self.view.combo_project['values'] = files
        if files and not self.view.combo_project.get():
            self.view.combo_project.set(files[0])
            self.on_project_select(None)

    def on_project_select(self, event):
        selected_file = self.view.combo_project.get()
        if selected_file:
            self.stars = self.db_service.load_stars(selected_file)

    def on_calculate(self):
        date_str = self.view.entry_date.get().strip()
        if not date_str:
            return messagebox.showwarning("Warning", "Enter a date (YYYY-MM-DD)")
        
        for item in self.view.tree.get_children():
            self.view.tree.delete(item)
            
        try:
            events = AstroCalcService.calculate_hourly_plan(self.stars, date_str)
            for ev in events:
                self.view.tree.insert("", tk.END, values=(
                    ev["time_str"], ev["star_name"], 
                    f"{ev['phase']:.4f}", f"{ev['altitude']:.1f}", ev["status"]
                ), tags=(ev["tag"],))
                
        except Exception as e:
            messagebox.showerror("Error", str(e))