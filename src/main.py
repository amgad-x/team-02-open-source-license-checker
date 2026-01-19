import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import ttkbootstrap as tb
from pathlib import Path
import json
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from parser import parse_Libs
from storage import save_project_license, load_project_license


class OSSCheckerGUI(tb.Window):
    def __init__(self):
        super().__init__(themename="superhero")

        # --- Grundlayout ---
        self.title("OSS Check mit CMake")
        self.geometry("980x620")
        self.resizable(False, False)

        self.selected_file = None
        self.libs = []

        # Fonts
        FONT_TITLE = ("Segoe UI", 24, "bold")
        FONT_SUBTITLE = ("Segoe UI", 12)
        FONT_NORMAL = ("Segoe UI", 11)

        # --- Titel ---
        title = ttk.Label(self, text="OSS Check mit CMake", font=FONT_TITLE)
        title.pack(pady=(20, 5))

        subtitle = ttk.Label(self, text="Bibliotheks- und Versionsanalyse", font=FONT_SUBTITLE)
        subtitle.pack(pady=(0, 20))

        # --- Projektlizenz Auswahl ---
        license_frame = ttk.Frame(self, padding=10)
        license_frame.pack(pady=(0, 10))

        ttk.Label(
            license_frame,
            text="Projektlizenz auswählen:",
            font=("Segoe UI", 11, "bold")
        ).pack(side="left", padx=(0, 10))

        # Unterstützte Lizenzen laden
        licenses_path = Path(__file__).parent.parent / "data" / "licenses.json"
        if licenses_path.exists():
            with open(licenses_path, "r", encoding="utf-8") as f:
                data = json.load(f)
                supported_licenses = data.get("licenses", [])
        else:
            supported_licenses = ["MIT", "Apache-2.0", "GPL-3.0"]

        self.project_license = tk.StringVar()

        # Vorher gespeicherte Lizenz laden
        loaded_license = load_project_license()
        if loaded_license:
            self.project_license.set(loaded_license)

        license_combo = ttk.Combobox(
            license_frame,
            textvariable=self.project_license,
            values=supported_licenses,
            state="readonly",
            width=30
        )
        license_combo.pack(side="left")

        # Button zum Speichern
        def save_license():
            selected = self.project_license.get()
            if selected:
                save_project_license(selected)
                self.status.config(text=f"Projektlizenz gespeichert: {selected}")
                messagebox.showinfo("Gespeichert", f"Projektlizenz '{selected}' wurde gespeichert.")

        ttk.Button(
            license_frame,
            text="💾 Speichern",
            bootstyle="info",
            command=save_license
        ).pack(side="left", padx=(10, 0))

        # --- Buttons Panel ---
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

        self.analyse_button = ttk.Button(
            button_panel,
            text="🟢 Analyse starten",
            bootstyle="success",
            command=self.run_analysis,
            **button_style
        )
        self.analyse_button.pack(side="left", padx=10)
        self.analyse_button.config(state="disabled")

        self.export_button = ttk.Button(
            button_panel,
            text="💾 Export",
            bootstyle="info",
            command=self.export_data,
            **button_style
        )
        self.export_button.pack(side="left", padx=10)
        self.export_button.config(state="disabled")

        ttk.Button(
            button_panel,
            text="❌ Beenden",
            bootstyle="danger-outline",
            command=self.destroy,
            **button_style
        ).pack(side="left", padx=10)

        # --- Statusanzeige ---
        status_frame = ttk.Frame(self, padding=10, bootstyle="secondary")
        status_frame.pack(fill="x", padx=20, pady=10)
        self.status = ttk.Label(status_frame, text="Status: Bereit", font=FONT_NORMAL)
        self.status.pack()

        # --- Tabelle ---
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
        self.table.column("version", width=120, anchor="center")
        self.table.column("license", width=200, anchor="center")
        self.table.column("status", width=140, anchor="center")
        self.table.column("explanation", width=380, anchor="center")

        self.table.pack(fill="both", expand=True)

    # --- Datei auswählen ---
    def select_cmake_file(self):
        path = filedialog.askopenfilename(
            title="CMakeLists.txt auswählen",
            filetypes=[("CMakeLists.txt",".txt")]
        )

        if path:
            self.selected_file = Path(path)
            self.status.config(text=f"Datei ausgewählt: {path}")
            self.analyse_button.config(state="normal")
            self.export_button.config(state="disabled")

    # --- Analyse starten ---
    def run_analysis(self):
        if not self.selected_file:
            return

        libs = parse_Libs(self.selected_file)
        if not libs:
            messagebox.showerror("Analysefehler", "Analyse fehlgeschlagen")
            return
        
        # 🔴 Prüfen, ob mindestens eine Lizenz fehlt
        libs_without_license = [
            lib for lib in libs
            if not lib.get("licenses") and not lib.get("license")
        ]

        if libs_without_license:
            messagebox.showwarning(
                "Lizenzinformationen unvollständig",
                "Es konnten nicht alle Lizenzen abgerufen werden.\n"
                "Bitte prüfen Sie Ihre Internetverbindung oder die Verfügbarkeit der Bibliotheken."
            )


        self.libs = libs

        # Tabelle leeren
        for item in self.table.get_children():
            self.table.delete(item)

        # Ergebnisse einfügen
        for lib in libs:
            licenses = lib.get("licenses", [])
            license_text = ", ".join(licenses) if licenses else (lib.get("license") or "Unbekannt")

            status = "Unknown"
            explanation = "No license information available"

            if licenses:
                if any(("MIT" in l.upper()) or ("APACHE" in l.upper()) or ("BSD" in l.upper()) for l in licenses):
                    status = "Compatible"
                    explanation = "At least one permissive license option is available"
                elif any(("GPL" in l.upper()) or ("AGPL" in l.upper()) for l in licenses):
                    status = "Not compatible"
                    explanation = "Only strong copyleft license options detected (GPL/AGPL)"
                else:
                    status = "Review required"
                    explanation = "License exists but requires manual review"
            else:
                single = (lib.get("license") or "").upper()
                if "MIT" in single or "APACHE" in single or "BSD" in single:
                    status = "Compatible"
                    explanation = "Permissive license detected"
                elif "GPL" in single or "AGPL" in single:
                    status = "Not compatible"
                    explanation = "Strong copyleft license detected"
                elif single:
                    status = "Review required"
                    explanation = "License detected but not categorized"

            self.table.insert("", "end", values=(
                lib.get("name"),
                lib.get("version"),
                license_text,
                status,
                explanation
            ))

        self.status.config(text=f"Analyse abgeschlossen – {len(libs)} Bibliotheken gefunden")
        self.export_button.config(state="normal")

    # --- Export ---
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
                licenses = lib.get("licenses", [])
                license_text = ", ".join(licenses) if licenses else (lib.get("license") or "Unbekannt")
                c.drawString(40, y, f"{lib['name']} | {lib['version']} | {license_text}")
                y -= 15
            c.save()


if __name__ == "__main__":
    app = OSSCheckerGUI()
    app.mainloop()
