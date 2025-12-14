import tkinter as tk
from tkinter import ttk, filedialog
import ttkbootstrap as tb
from pathlib import Path

from parser import parse_Libs


class OSSCheckerGUI(tb.Window):
    def __init__(self):
        super().__init__(themename="darkly")

        # Grundlayout
        self.title("OSS Check mit CMake")
        self.geometry("980x620")
        self.resizable(False, False)

        self.selected_file = None

        # Titel
        title = ttk.Label(self, text="OSS Check mit CMake", font=("Segoe UI", 24, "bold"))
        title.pack(pady=(20, 5))

        subtitle = ttk.Label(self, text="Bibliotheks- und Versionsanalyse", font=("Segoe UI", 12))
        subtitle.pack(pady=(0, 20))

        # Buttons
        button_panel = ttk.Frame(self, padding=15)
        button_panel.pack()

        button_style = {"width": 20, "padding": 8}

        ttk.Button(
            button_panel,
            text="📁 Datei auswählen",
            bootstyle="secondary",
            command=self.select_cmake_file,
            **button_style
        ).pack(side="left", padx=10)

        ttk.Button(
            button_panel,
            text="🟢 Analyse starten",
            bootstyle="success",
            command=self.run_analysis,
            **button_style
        ).pack(side="left", padx=10)

        ttk.Button(
            button_panel,
            text="❌ Beenden",
            bootstyle="danger",
            command=self.destroy,
            **button_style
        ).pack(side="left", padx=10)

        # Statusanzeige
        self.status = ttk.Label(self, text="Status: Bereit", font=("Segoe UI", 12))
        self.status.pack(pady=10)

        # Tabelle
        table_container = ttk.Frame(self)
        table_container.pack(fill="both", expand=True, padx=20, pady=10)

        self.table = ttk.Treeview(
            table_container,
            columns=("name", "version", "license"),
            show="headings",
            height=15
        )

        self.table.heading("name", text="Bibliothek")
        self.table.heading("version", text="Version")
        self.table.heading("license", text="License")

        self.table.column("name", width=320, anchor="center")
        self.table.column("version", width=150, anchor="center")
        self.table.column("license", width=200, anchor="center")

        self.table.pack(fill="both", expand=True)

    # Datei auswählen
    def select_cmake_file(self):
        path = filedialog.askopenfilename(
            title="CMakeLists.txt auswählen",
            filetypes=[("CMakeLists.txt", "CMakeLists.txt")]
        )

        if path:
            self.selected_file = Path(path)
            self.status.config(text=f"Datei ausgewählt: {path}")
        else:
            self.status.config(text="Keine Datei ausgewählt")

    # Analyse
    def run_analysis(self):
        if not self.selected_file:
            self.status.config(text="❌ Bitte zuerst eine Datei auswählen!")
            return

        libs = parse_Libs(self.selected_file)
        if libs is None:
            self.status.config(text="❌ Datei nicht gefunden!")
            return

        # Tabelle leeren
        for item in self.table.get_children():
            self.table.delete(item)

        # Ergebnisse anzeigen 
        for lib in libs:
            name = lib.get("name", "")
            version = lib.get("version", "")
            license_value = lib.get("license") or "Unbekannt"

            self.table.insert(
                "",
                "end",
                values=(name, version, license_value)
            )

        self.status.config(
            text=f"Analyse abgeschlossen – {len(libs)} Bibliotheken gefunden"
        )


if __name__ == "__main__":
    app = OSSCheckerGUI()
    app.mainloop()
