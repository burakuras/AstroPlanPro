import tkinter as tk
from config.settings import COLOR_BG_MAIN, resource_path
from views.style import ThemeManager

class BaseWindow:
    def setup_base_properties(self, title: str, geometry: str):
        self.title(title)
        self.geometry(geometry)
        self.configure(bg=COLOR_BG_MAIN)
        try:
            self.iconbitmap(resource_path("icon.ico"))
        except Exception:
            pass
        ThemeManager.apply_modern_theme(self)

class BaseModalWindow(tk.Toplevel, BaseWindow):
    def __init__(self, title: str, geometry: str):
        super().__init__()
        self.setup_base_properties(title, geometry)