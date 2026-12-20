import tkinter as tk
from tkinter import messagebox
from views.astrophotography_view import AstrophotographyView
from services.dso_service import DSOService

class AstrophotographyController:
    def __init__(self, db_service, parent):
        # db_service ileride özel katalog eklemek istersen diye alındı, şu an dahili servis kullanıyoruz
        self.view = AstrophotographyView(self, parent)

    def on_find_targets(self):
        date_str = self.view.entry_date.get().strip()
        if not date_str:
            return messagebox.showwarning("Warning", "Enter a valid date (YYYY-MM-DD)")
        
        for item in self.view.tree.get_children():
            self.view.tree.delete(item)
            
        try:
            # Algoritmayı çalıştır (Sınırlar: Dec 72, Mag 11)
            targets = DSOService.get_best_targets(date_str, max_dec=72.0, max_mag=11.0)
            
            if not targets:
                messagebox.showinfo("Result", "No suitable targets found for this night fitting the strict constraints.")
                return
                
            for t in targets:
                # En iyi hedefleri yeşil/vurgulu renkle göstermek için tag eklenebilir
                tag = "excellent" if t["max_alt"] >= 60.0 else "normal"
                
                self.view.tree.insert("", tk.END, values=(
                    t["name"], t["type"], f"{t['mag']} mag", 
                    t["size"], f"{t['max_alt']}°", t["best_time"]
                ), tags=(tag,))
                
            # Tablo renkleri
            self.view.tree.tag_configure("excellent", foreground="#99ff99")
            self.view.tree.tag_configure("normal", foreground="white")
                
        except Exception as e:
            messagebox.showerror("Error", f"Failed to calculate targets: {str(e)}")