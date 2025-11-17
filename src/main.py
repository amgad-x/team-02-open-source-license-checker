import tkinter as tk
from tkinter import ttk, filedialog
import ttkbootstrap as tb


class OSSCheckerGUI(tb.Window):
    def __init__(root):
        super().__init__(themename="darkly")

        root.title("OSS Check mit CMake")
        root.geometry("980x620")
        root.resizable(False, False)

        # Titelbereich
        
        title = ttk.Label(
            root,
            text="OSS Check mit CMake",
            font=("Segoe UI", 24, "bold")
        )

        title.pack(pady=(20, 5))

        subtitle = ttk.Label(
            root,
            text="Open-Source-Lizenzanalyse für CMake-Projekte",
            font=("Segoe UI", 12)
        )
        subtitle.pack(pady=(0, 20))

        
        # ZENTRIERTES Button-Panel (keine rechte Leere!)
        
        
        panel_bg = ttk.Frame(root, padding=15)
        panel_bg.pack(fill="x", padx=30, pady=10)

        # Inneres Panel — wird automatisch zentriert
        button_panel = ttk.Frame(panel_bg)
        button_panel.pack()

        btn_style = {"width": 20, "padding": 10}

        root.btn_load = ttk.Button(
            button_panel,
            text="📁  Projekt laden",
            bootstyle="secondary",
            command=root.load_project,
            **btn_style
        )
        root.btn_load.pack(side="left", padx=10)

        root.btn_scan = ttk.Button(
            button_panel,
            text="🟢  Scan starten",
            bootstyle="success",
            command=root.start_scan,
            **btn_style
        )
        root.btn_scan.pack(side="left", padx=10)

        root.btn_report = ttk.Button(
            button_panel,
            text="📄  Bericht anzeigen",
            bootstyle="info",
            command=root.show_report,
            **btn_style
        )
        root.btn_report.pack(side="left", padx=10)

        
        # Statusanzeige
    
        root.status_label = ttk.Label(
            root,
            text="Status: Bereit",
            font=("Segoe UI", 12)
        )
        root.status_label.pack(pady=(15, 10))

       
        # Ergebnistabelle
       
        table_frame = ttk.Frame(root)
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        columns = ("name", "version", "license", "source", "compatibility")

        root.table = ttk.Treeview(
            table_frame,
            columns=columns,
            show="headings",
            height=12
        )

        col_titles = {
            "name": "Name",
            "version": "Version",
            "license": "Lizenz",
            "source": "Quelle",
            "compatibility": "Kompatibilität"
        }

        for col, title in col_titles.items():
            root.table.heading(col, text=title)
            root.table.column(col, width=150, anchor="center")

        root.table.pack(fill="both", expand=True)

   
    # Funktionen für buttons
    
    def load_project(self):
        path = filedialog.askdirectory()
        if path:
            self.status_label.config(text=f"Projekt geladen: {path}")

    def start_scan(self):
        self.status_label.config(text="Status: Scan läuft…")

    def show_report(self):
        self.status_label.config(text="Bericht wird geöffnet…")



# Startpunkt

if __name__ == "__main__":
    app = OSSCheckerGUI()
    app.mainloop()
