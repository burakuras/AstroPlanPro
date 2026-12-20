import tkinter as tk
from tkinter import messagebox
from views.yearly_visibility_view import YearlyVisibilityView
from services.astro_calc import AstroCalcService

class YearlyVisibilityController:
    def __init__(self, db_service, parent):
        self.db_service = db_service
        self.view = YearlyVisibilityView(self, parent)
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
            star_names = [s.name for s in self.stars]
            self.view.combo_star['values'] = star_names
            if star_names:
                self.view.combo_star.set(star_names[0])
            else:
                self.view.combo_star.set("")

    def on_plot(self):
        star_name = self.view.combo_star.get()
        year_str = self.view.entry_year.get().strip()
        
        if not star_name or not year_str:
            return messagebox.showwarning("Warning", "Select a star and enter a year.")
            
        try:
            year = int(year_str)
        except ValueError:
            return messagebox.showerror("Error", "Year must be a valid number.")

        star = next((s for s in self.stars if s.name == star_name), None)
        if not star:
            return messagebox.showerror("Error", "Star not found in current project.")
            
        try:
            day_of_year, altitudes_midnight = AstroCalcService.calculate_yearly_visibility(star, year)
            self.view.draw_plot(day_of_year, altitudes_midnight, star.name, year)
        except Exception as e:
            messagebox.showerror("Error", str(e))