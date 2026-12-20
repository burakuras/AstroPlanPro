import tkinter as tk
from tkinter import messagebox
from views.visibility_view import VisibilityView
from services.astro_calc import AstroCalcService

class VisibilityController:
    def __init__(self, db_service, parent):
        self.db_service = db_service
        self.view = VisibilityView(self, parent)
        self._load_projects()
        
        self.view.combo_project.bind("<Button-1>", lambda e: self._load_projects())

    def _load_projects(self):
        files = self.db_service.get_project_files()
        self.view.combo_project['values'] = files
        if files and not self.view.combo_project.get():
            self.view.combo_project.set(files[0])

    def on_plot(self):
        selected_proj = self.view.combo_project.get()
        date_str = self.view.entry_date.get().strip()
        
        if not selected_proj or not date_str:
            return messagebox.showwarning("Warning", "Select a project and enter a date.")
            
        stars = self.db_service.load_stars(selected_proj)
        if not stars:
            return messagebox.showinfo("Info", "No stars found in this project.")
            
        try:
            time_labels, alt_data = AstroCalcService.calculate_nightly_altitudes(stars, date_str)
            self.view.draw_plot(time_labels, alt_data)
        except Exception as e:
            messagebox.showerror("Error", str(e))