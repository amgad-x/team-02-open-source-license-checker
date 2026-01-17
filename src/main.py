import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import ttkbootstrap as tb
from pathlib import Path
import json

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from parser import parse_Libs


class OSSCheckerGUI(tb.Window):
    def __init__(self):
        super().__init__(themename="superhero")

        # Grundlayout
        self.title("OSS Check mit CMake")
        self.geometry("980x620")
        self.resizable(False, False)

        self.selected_file = None
        self.libs = []

        # Fonts
        FONT_TITLE = ("Segoe UI", 24, "bold")
        FONT_SUBTITLE = ("Segoe UI", 12)
        FONT_NORMAL = ("Segoe UI", 11)


        # Header
        title = ttk.Label(self, text="OSS Check mit CMake", font=FONT_TITLE)
        title.pack(pady=(20, 5))

        
        subtitle = ttk.Label(self, text="Bibliotheks- und Versionsanalyse", font=FONT_SUBTITLE)
        subtitle.pack(pady=(0, 20))

        # Buttons
        button_panel = ttk.Frame(self, padding=15)
        button_panel.pack()

        button_style = {"width": 20, "padding": 8}

         # File select button (always enabled)
        ttk.Button(
            button_panel,
            text="📁 Datei auswählen",
            bootstyle="secondary",
            command=self.select_cmake_file,
            **button_style
        ).pack(side="left", padx=10)

         # Analyse button (disabled until file is selected)
        self.analyse_button = ttk.Button(
            button_panel,
            text="🟢 Analyse starten",
            bootstyle="success",
            command=self.run_analysis,
            **button_style
        )
        self.analyse_button.pack(side="left", padx=10)
        self.analyse_button.config(state="disabled")

         # Export button (disabled until analysis is done)
        self.export_button = ttk.Button(
            button_panel,
            text="💾 Export",
            bootstyle="info",
            command=self.export_data,
            **button_style
        )
        self.export_button.pack(side="left", padx=10)
        self.export_button.config(state="disabled")

         # Exit button
        ttk.Button(
            button_panel,
            text="❌ Beenden",
            bootstyle="danger-outline",
            command=self.destroy,
            **button_style
        ).pack(side="left", padx=10)

        # Status bar
        status_frame = ttk.Frame(self, padding=10, bootstyle="secondary")
        status_frame.pack(fill="x", padx=20, pady=10)
        self.status = ttk.Label(status_frame, text="Status: Bereit", font=FONT_NORMAL)
        self.status.pack()

        # Table
        table_container = ttk.Frame(self)
        table_container.pack(fill="both", expand=True, padx=20, pady=10)

        self.table = ttk.Treeview(
            table_container,
            columns=("name", "version", "license", "status", "explanation"),
            show="headings",
            height=15
        )

        self.table.heading("name", text="Bibliothek")
        self.table.heading("version", text="Version")
        self.table.heading("license", text="Lizenz")
        self.table.heading("status", text="Status")
        self.table.heading("explanation", text="Begründung")

        self.table.column("name", width=200, anchor="center")
        self.table.column("version", width=150, anchor="center")
        self.table.column("license", width=200, anchor="center")
        self.table.column("status", width=100, anchor="center")
        self.table.column("explanation", width=200, anchor="center")


        self.table.pack(fill="both", expand=True)

    # File selection
    def select_cmake_file(self):
        path = filedialog.askopenfilename(
            title="CMakeLists.txt auswählen",
            filetypes=[("CMakeLists.txt", ".txt")]
        )

        if path:
            self.selected_file = Path(path)
            self.status.config(text=f"Datei ausgewählt: {path}")
            self.analyse_button.config(state="normal")
            self.export_button.config(state="disabled")
     
     #Analysis
    def run_analysis(self):
        if not self.selected_file:
            return

        libs = parse_Libs(self.selected_file)
        if not libs:
            messagebox.showerror("Analysefehler", "Analyse fehlgeschlagen")
            return

        self.libs = libs
        
        # Clear table
        for item in self.table.get_children():
            self.table.delete(item)

        # Insert results
        for lib in libs:
            self.table.insert(
                "",
                "end",
                values=(lib.get("name"), lib.get("version"), lib.get("license") or "Unbekannt")
            )

        self.status.config(text=f"Analyse abgeschlossen – {len(libs)} Bibliotheken gefunden")
        self.export_button.config(state="normal")

        
    # Export
    def export_data(self):
        if not self.libs:
            return

        save_path = filedialog.asksaveasfilename(
            title="Export speichern",
            defaultextension=".json",
            filetypes=[("JSON-Datei", "*.json"), ("PDF-Datei", "*.pdf")]
        )

        if not save_path:
            return

        if save_path.endswith(".json"):
            with open(save_path, "w", encoding="utf-8") as f:
                json.dump(self.libs, f, indent=4, ensure_ascii=False)
        else:
            c = canvas.Canvas(save_path, pagesize=A4)
            y = A4[1] - 40
            for lib in self.libs:
                c.drawString(40, y, f"{lib['name']} | {lib['version']} | {lib.get('license','Unbekannt')}")
                y -= 15
            c.save()


if __name__ == "__main__":
    app = OSSCheckerGUI()
    app.mainloop()
