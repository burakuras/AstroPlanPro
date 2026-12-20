import tkinter as tk
from tkinter import messagebox
from views.project_manager_view import ProjectManagerView
from models.star import Star
from services.simbad_service import SimbadService
from services.vsx_service import VSXService

class ProjectManagerController:
    def __init__(self, db_service, parent):
        self.db_service = db_service
        self.view = ProjectManagerView(self, parent)
        self.stars = []
        self._load_projects()

    def _load_projects(self):
        files = self.db_service.get_project_files()
        self.view.combo_project['values'] = files
        if files:
            self.view.combo_project.set(files[0])
            self.on_project_select(None)

    def on_create_project(self):
        new_name = self.view.entry_new_proj.get().strip()
        if not new_name:
            return messagebox.showwarning("Warning", "Enter a project name.")
        
        filename = self.db_service.create_project(new_name)
        self.view.entry_new_proj.delete(0, tk.END)
        self._load_projects()
        self.view.combo_project.set(filename)
        self.on_project_select(None)
        messagebox.showinfo("Success", f"Project '{filename}' created!")

    def on_project_select(self, event):
        selected = self.view.combo_project.get()
        if selected:
            self.stars = self.db_service.load_stars(selected)
            self._refresh_list()

    def _refresh_list(self):
        for item in self.view.tree.get_children():
            self.view.tree.delete(item)
        for s in self.stars:
            self.view.tree.insert("", tk.END, values=(s.name, s.ra, s.dec, s.epoch, s.period))

    def on_fetch_simbad(self):
        name = self.view.entries["Star Name:"].get().strip()
        if not name: return messagebox.showwarning("Warning", "Enter star name.")
        self.view.btn_simbad.config(text="Searching...")
        SimbadService.fetch_coordinates_async(
            name,
            lambda ra, dec: self.view.main_frame.after(0, lambda: self._simbad_success(ra, dec)),
            lambda err: self.view.main_frame.after(0, lambda: self._simbad_error(err))
        )

    def _simbad_success(self, ra, dec):
        self.view.entries["RA (deg):"].delete(0, tk.END)
        self.view.entries["RA (deg):"].insert(0, f"{ra:.6f}")
        self.view.entries["Dec (deg):"].delete(0, tk.END)
        self.view.entries["Dec (deg):"].insert(0, f"{dec:.6f}")
        self.view.btn_simbad.config(text="Fetch RA/Dec (Simbad)")

    def _simbad_error(self, err):
        messagebox.showerror("Error", err)
        self.view.btn_simbad.config(text="Fetch RA/Dec (Simbad)")

    def on_fetch_vsx(self):
        name = self.view.entries["Star Name:"].get().strip()
        if not name: return messagebox.showwarning("Warning", "Enter star name.")
        self.view.btn_vsx.config(text="Searching...")
        VSXService.fetch_data_async(
            name,
            lambda p, e, src: self.view.main_frame.after(0, lambda: self._vsx_success(p, e)),
            lambda err: self.view.main_frame.after(0, lambda: self._vsx_error(err))
        )

    def _vsx_success(self, period, epoch):
        self.view.entries["Period (d):"].delete(0, tk.END)
        self.view.entries["Period (d):"].insert(0, str(period))
        if epoch:
            self.view.entries["Epoch (HJD):"].delete(0, tk.END)
            self.view.entries["Epoch (HJD):"].insert(0, str(epoch))
        self.view.btn_vsx.config(text="Fetch Ep/Per (VSX)")

    def _vsx_error(self, err):
        messagebox.showerror("Error", err)
        self.view.btn_vsx.config(text="Fetch Ep/Per (VSX)")

    def on_add_star(self):
        if not self.view.combo_project.get():
            return messagebox.showwarning("Warning", "Select a project first.")
        try:
            name = self.view.entries["Star Name:"].get().strip()
            if not name:
                return messagebox.showwarning("Warning", "Star name is required.")

            ra_str = self.view.entries["RA (deg):"].get().strip()
            dec_str = self.view.entries["Dec (deg):"].get().strip()
            epoch_str = self.view.entries["Epoch (HJD):"].get().strip()
            period_str = self.view.entries["Period (d):"].get().strip()
            
            # Eğer değer girilmişse float'a çevir, boşsa 0.0 kabul et
            ra = float(ra_str) if ra_str else 0.0
            dec = float(dec_str) if dec_str else 0.0
            epoch = float(epoch_str) if epoch_str else 0.0
            period = float(period_str) if period_str else 0.0
            
            new_star = Star(name=name, ra=ra, dec=dec, epoch=epoch, period=period)
            updated = False
            for i, s in enumerate(self.stars):
                if s.name.lower() == name.lower():
                    self.stars[i] = new_star
                    updated = True
                    break
            if not updated:
                self.stars.append(new_star)
                
            self.db_service.save_stars(self.stars)
            self._refresh_list()
            messagebox.showinfo("Success", f"{name} saved.")
        except ValueError:
            messagebox.showerror("Error", "Please enter valid numerical values.")
        except Exception as e:
            messagebox.showerror("Error", f"Failed to save star: {str(e)}")

    def on_delete_star(self):
        selected = self.view.tree.selection()
        if not selected: return
        name = self.view.tree.item(selected[0])['values'][0]
        
        self.stars = [s for s in self.stars if s.name != name]
        self.db_service.save_stars(self.stars)
        self._refresh_list()