import tkinter as tk
from tkinter import messagebox
from views.planner_view import PlannerView
from services.astro_calc import AstroCalcService

class PlannerController:
    def __init__(self, db_service, parent):
        self.db_service = db_service
        self.view = PlannerView(self, parent)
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
        
        # Tabloyu temizle
        for item in self.view.tree.get_children():
            self.view.tree.delete(item)
            
        try:
            # Hesaplamayı yap ve sonuçları tabloya ekle
            events = AstroCalcService.calculate_daily_plan(self.stars, date_str)
            for ev in events:
                # 'values' kısmına sadece görsel verileri ekliyoruz
                # ev['exact_phase'] değerini gizli olarak iid (index) ile eşleştireceğiz
                self.view.tree.insert("", tk.END, values=(
                    ev["star_name"], ev["min_type"], ev["min_time"], 
                    ev["obs_start"], ev["obs_end"], ev["alt_start"], ev["alt_min"]
                ), tags=(ev["tag"],))
                
        except Exception as e:
            messagebox.showerror("Error", str(e))

    def on_row_select(self, event):
        """Satıra tıklandığında tam fazı bulup grafiği günceller."""
        selected = self.view.tree.selection()
        if not selected: return
        
        item_values = self.view.tree.item(selected[0], "values")
        star_name = item_values[0]
        min_time = item_values[2]
        
        # Güncel planı tekrar kontrol edip seçilen satırın tam fazını buluyoruz
        date_str = self.view.entry_date.get().strip()
        try:
            events = AstroCalcService.calculate_daily_plan(self.stars, date_str)
            for ev in events:
                # İsim ve minimum zamanı ile eşleşen satırın fazını grafiğe bas
                if ev["star_name"] == star_name and ev["min_time"] == min_time:
                    self.view.update_plot(ev["exact_phase"])
                    break
        except Exception as e:
            print(f"Grafik güncellenirken hata: {e}")