from tkinter import ttk
from config.settings import (
    COLOR_BG_MAIN, COLOR_CARD_BG, COLOR_INPUT_BG, 
    COLOR_ACCENT, COLOR_TEXT_MAIN, COLOR_TEXT_SEC
)

class ThemeManager:
    @staticmethod
    def apply_modern_theme(root):
        style = ttk.Style(root)
        style.theme_use('clam')
        
        style.configure(".", background=COLOR_BG_MAIN, foreground=COLOR_TEXT_MAIN, borderwidth=0)
        style.configure("Card.TFrame", background=COLOR_CARD_BG)
        style.configure("Header.TLabel", background=COLOR_BG_MAIN, foreground=COLOR_TEXT_MAIN, font=("Segoe UI", 18, "bold"))
        style.configure("CardTitle.TLabel", background=COLOR_CARD_BG, foreground=COLOR_ACCENT, font=("Segoe UI", 11, "bold"))
        style.configure("Normal.TLabel", background=COLOR_CARD_BG, foreground=COLOR_TEXT_SEC, font=("Segoe UI", 10))
        style.configure("Modern.TEntry", fieldbackground=COLOR_INPUT_BG, foreground=COLOR_TEXT_MAIN, insertcolor=COLOR_TEXT_MAIN, borderwidth=5, relief="flat")
        
        style.configure("Accent.TButton", background=COLOR_ACCENT, foreground="#000000", font=("Segoe UI", 9, "bold"), borderwidth=0, padding=5)
        style.map("Accent.TButton", background=[('active', COLOR_TEXT_MAIN), ('pressed', '#aaaaaa')])

        style.configure("VSX.TButton", background="#2196F3", foreground="#ffffff", font=("Segoe UI", 9, "bold"), borderwidth=0, padding=5)
        style.map("VSX.TButton", background=[('active', '#64b5f6'), ('pressed', '#1976d2')])

        style.configure("TCombobox", fieldbackground=COLOR_INPUT_BG, background=COLOR_INPUT_BG, foreground=COLOR_TEXT_MAIN, arrowcolor=COLOR_TEXT_MAIN, borderwidth=5)
        style.map('TCombobox', fieldbackground=[('readonly', COLOR_INPUT_BG)])
        style.map('TCombobox', selectbackground=[('readonly', COLOR_INPUT_BG)])
        style.map('TCombobox', selectforeground=[('readonly', COLOR_TEXT_MAIN)])

        style.configure("Treeview", background=COLOR_CARD_BG, foreground=COLOR_TEXT_MAIN, fieldbackground=COLOR_CARD_BG, font=("Consolas", 10), borderwidth=0, rowheight=28)
        style.configure("Treeview.Heading", background="#252525", foreground=COLOR_TEXT_SEC, font=("Segoe UI", 9, "bold"), borderwidth=0, relief="flat")
        style.map("Treeview.Heading", background=[('active', '#303030')])
        
        style.configure("Vertical.TScrollbar", background=COLOR_CARD_BG, troughcolor=COLOR_CARD_BG, arrowcolor=COLOR_TEXT_SEC, borderwidth=0, relief="flat")