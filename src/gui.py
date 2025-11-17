import tkinter as tk
from tkinter import ttk, filedialog
import ttkbootstrap as tb


class OSSCheckerGUI(tb.Window):
    def __init__(self):
        super().__init__(themename="darkly")

        self.title("OSS Check mit CMake")
        self.geometry("980x620")
        self.resizable(False, False)

        # Titelbereich
        
        title = ttk.Label(
            self,
            text="OSS Check mit CMake",
            font=("Segoe UI", 24, "bold")
        )

        title.pack(pady=(20, 5))

        subtitle = ttk.Label(
            self,
            text="Open-Source-Lizenzanalyse für CMake-Projekte",
            font=("Segoe UI", 12)
        )
        subtitle.pack(pady=(0, 20))

        
        # ZENTRIERTES Button-Panel (keine rechte Leere!)
        
        
        panel_bg = ttk.Frame(self, padding=15)
        panel_bg.pack(fill="x", padx=30, pady=10)

        # Inneres Panel — wird automatisch zentriert
        button_panel = ttk.Frame(panel_bg)
        button_panel.pack()

        btn_style = {"width": 20, "padding": 10}

        self.btn_load = ttk.Button(
            button_panel,
            text="📁  Projekt laden",
            bootstyle="secondary",
            command=self.load_project,
            **btn_style
        )
        self.btn_load.pack(side="left", padx=10)

        self.btn_scan = ttk.Button(
            button_panel,
            text="🟢  Scan starten",
            bootstyle="success",
            command=self.start_scan,
            **btn_style
        )
        self.btn_scan.pack(side="left", padx=10)

        self.btn_report = ttk.Button(
            button_panel,
            text="📄  Bericht anzeigen",
            bootstyle="info",
            command=self.show_report,
            **btn_style
        )
        self.btn_report.pack(side="left", padx=10)

        
        # Statusanzeige
    
        self.status_label = ttk.Label(
            self,
            text="Status: Bereit",
            font=("Segoe UI", 12)
        )
        self.status_label.pack(pady=(15, 10))

       
        # Ergebnistabelle
       
        table_frame = ttk.Frame(self)
        table_frame.pack(fill="both", expand=True, padx=20, pady=10)

        columns = ("name", "version", "license", "source", "compatibility")

        self.table = ttk.Treeview(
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
            self.table.heading(col, text=title)
            self.table.column(col, width=150, anchor="center")

        self.table.pack(fill="both", expand=True)

   
    # Funktionen (Dummys – deine Gruppe füllt das später!)
    
    def load_project(self):
        path = filedialog.askdirectory()
        if path:
            self.status_label.config(text=f"Projekt geladen: {path}")

    def start_scan(self):
        self.status_label.config(text="Status: Scan läuft…")
        # Scan-Funktion kommt von deiner Gruppe
        # Du machst nur GUI!

    def show_report(self):
        self.status_label.config(text="Bericht wird geöffnet…")
        # Bericht-Funktion kommt von deiner Gruppe



# Startpunkt

if __name__ == "__main__":
    app = OSSCheckerGUI()
    app.mainloop()
