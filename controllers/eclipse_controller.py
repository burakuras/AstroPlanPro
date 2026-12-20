import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from views.eclipse_view import EclipseView
from services.astro_calc import AstroCalcService

class EclipseController:
    def __init__(self, db_service):
        self.db_service = db_service
        self.stars = self.db_service.load_stars()
        star_names = [s.name for s in self.stars]
        self.view = EclipseView(self, star_names)

    def on_calculate_eclipses(self):
        star_name = self.view.star_var.get()
        if not star_name:
            return messagebox.showwarning("Warning", "Please select a star")
        
        star = next((s for s in self.stars if s.name == star_name), None)
        if not star:
            return
        
        selected_phases = []
        phase_names = {
            "0.00": "Primary Eclipse", 
            "0.25": "Quadrature 1", 
            "0.50": "Secondary Eclipse", 
            "0.75": "Quadrature 2"
        }
        
        for phase_str, var in self.view.phase_checks.items():
            if var.get():
                selected_phases.append((float(phase_str), phase_names[phase_str]))
        
        if not selected_phases:
            return messagebox.showwarning("Warning", "Please select at least one phase")
        
        try:
            start_date = datetime.strptime(self.view.start_date_var.get(), "%Y-%m-%d")
            end_date = datetime.strptime(self.view.end_date_var.get(), "%Y-%m-%d")
            phase_tolerance = float(self.view.phase_var.get())
            min_alt = float(self.view.alt_var.get())
        except Exception as e:
            return messagebox.showerror("Error", f"Invalid input: {str(e)}")
        
        for item in self.view.tree_results.get_children():
            self.view.tree_results.delete(item)
        
        events = AstroCalcService.calculate_eclipses(
            star, start_date, end_date, selected_phases, phase_tolerance, min_alt
        )
        
        if not events:
            return messagebox.showinfo("No Events", "No observable night-time events found in the specified period.")
            
        for ev in events:
            self.view.tree_results.insert("", tk.END, values=(
                ev.datetime.strftime("%Y-%m-%d"),
                ev.datetime.strftime("%H:%M"),
                f"{ev.phase:.4f}",
                ev.phase_type,
                f"{ev.altitude:.1f}"
            ), tags=(ev.tag,))