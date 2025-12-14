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

        # Titel
        FONT_TITLE = ("Segoe UI", 24, "bold")
        FONT_SUBTITLE = ("Segoe UI", 12)
        FONT_NORMAL = ("Segoe UI", 11)

        title = ttk.Label(self, text="OSS Check mit CMake", font=FONT_TITLE)
        title.pack(pady=(20, 5))

        subtitle = ttk.Label(self, text="Bibliotheks- und Versionsanalyse", font=FONT_SUBTITLE)
        subtitle.pack(pady=(0, 20))

        # Buttons
        button_panel = ttk.Frame(self, padding=15)
        button_panel.pack()

        button_style = {"width": 20, "padding": 8}

        ttk.Button(
            button_panel,
            text="📁 Datei auswählen",
            bootstyle="secondary-outline",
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
            text="💾 Export",
            bootstyle="info",
            command=self.export_data,
            **button_style
        ).pack(side="left", padx=10)

        ttk.Button(
            button_panel,
            text="❌ Beenden",
            bootstyle="danger-outline",
            command=self.destroy,
            **button_style
        ).pack(side="left", padx=10)

        # Statusanzeige
        status_frame = ttk.Frame(self, padding=10, bootstyle="secondary")
        status_frame.pack(fill="x", padx=20, pady=10)
        self.status = ttk.Label(
            status_frame,
            text="Status: Bereit",
            font=FONT_NORMAL
        )
        self.status.pack()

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
        self.table.heading("license", text="Lizenz")

        self.table.column("name", width=320, anchor="center")
        self.table.column("version", width=150, anchor="center")
        self.table.column("license", width=200, anchor="center")

        self.table.tag_configure("oddrow", background="#2b2b2b")
        self.table.tag_configure("evenrow", background="#1f1f1f")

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
            messagebox.showwarning(
                "Keine Datei ausgewählt",
                "Bitte wählen Sie zuerst eine CMakeLists.txt aus."
            )
            return

        libs = parse_Libs(self.selected_file)
        if libs is None:
            messagebox.showerror(
                "Analysefehler",
                "Die Datei konnte nicht analysiert werden."
            )
            return

        self.libs = libs

        for item in self.table.get_children():
            self.table.delete(item)

        for lib in libs:
            self.table.insert(
                "",
                "end",
                values=(
                    lib.get("name"),
                    lib.get("version"),
                    lib.get("license") or "Unbekannt"
                )
            )

        self.status.config(
            text=f"Analyse abgeschlossen – {len(libs)} Bibliotheken gefunden"
        )

    # Export als JSON oder PDF
    def export_data(self):
        if not self.libs:
            messagebox.showwarning(
                "Kein Export möglich",
                "Bitte führen Sie zuerst eine Analyse durch."
            )
            return

        save_path = filedialog.asksaveasfilename(
            title="Export speichern",
            defaultextension=".json",
            filetypes=[
                ("JSON-Datei", "*.json"),
                ("PDF-Datei", "*.pdf")
            ]
        )

        if not save_path:
            return

        try:
            if save_path.endswith(".json"):
                self.export_json(save_path)
            elif save_path.endswith(".pdf"):
                self.export_pdf(save_path)

            messagebox.showinfo(
                "Export erfolgreich",
                "Die Datei wurde erfolgreich gespeichert."
            )

        except Exception:
            messagebox.showerror(
                "Exportfehler",
                "Die Datei konnte nicht exportiert werden."
            )

    def export_json(self, path):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.libs, f, indent=4, ensure_ascii=False)

    def export_pdf(self, path):
        c = canvas.Canvas(path, pagesize=A4)
        width, height = A4

        y = height - 40
        c.setFont("Helvetica", 10)
        c.drawString(40, y, "OSS Bibliotheksanalyse")
        y -= 30

        for lib in self.libs:
            text = f"{lib.get('name')} | {lib.get('version')} | {lib.get('license') or 'Unbekannt'}"
            c.drawString(40, y, text)
            y -= 15
            if y < 40:
                c.showPage()
                y = height - 40

        c.save()


if __name__ == "__main__":
    app = OSSCheckerGUI()
    app.mainloop()
