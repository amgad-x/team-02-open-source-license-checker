import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import ttkbootstrap as tb
import threading
from pathlib import Path
import json
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from parser import parse_Libs
from storage import save_project_license, load_project_license


# ------------------------------------------------------------
# Load library license category mapping
# ------------------------------------------------------------
LICENSE_CATEGORY_MAP = {}

BASE_DIR = Path(__file__).resolve().parents[1]
mapping_path = BASE_DIR / "data" / "liblicenses.json"

# Load mapping file if it exists
if mapping_path.exists():
    with open(mapping_path, "r", encoding="utf-8") as f:
        LICENSE_CATEGORY_MAP = json.load(f)


def evaluate_compatibility(project_license: str, lib_licenses: list[str]) -> tuple[str, str]:
    """
    Very simple compatibility rules (sprint-friendly):
    - Permissive project: permissive libs are OK
    - Weak copyleft: OK with restrictions
    - Strong copyleft: not compatible
    - Copyleft projects are handled more generously (simplified)
    - If multiple licenses exist, the best result is used
    """
    proj = (project_license or "").upper()

    # No license data available
    if not lib_licenses:
        return "❓", "Keine Lizenzinformationen verfügbar"

    def categorize(lic: str) -> str:
        # Assign license to a coarse category
        if not lic:
            return "unknown"

        raw = lic.strip()

        # Direct mapping lookup
        if raw in LICENSE_CATEGORY_MAP:
            return LICENSE_CATEGORY_MAP[raw]

        # Case-insensitive mapping lookup
        for k, v in LICENSE_CATEGORY_MAP.items():
            if k.lower() == raw.lower():
                return v

        # Fallback heuristics
        lic_up = raw.upper()

        if "AGPL" in lic_up:
            return "strong_copyleft"
        if "GPL" in lic_up and "LGPL" not in lic_up:
            return "strong_copyleft"
        if "LGPL" in lic_up or "MPL" in lic_up:
            return "weak_copyleft"
        if any(x in lic_up for x in ["MIT", "APACHE", "BSD", "ISC", "ZLIB"]):
            return "permissive"

        return "unknown"

    proj_type = categorize(proj)
    results = []

    for lic in lib_licenses:
        t = categorize(lic)

        # Rules for permissive projects
        if proj_type == "permissive":
            if t == "permissive":
                results.append(("✅", "Kompatibel"))
            elif t == "weak_copyleft":
                results.append(("⚠️", "Kompatibel mit Einschränkungen"))
            elif t == "strong_copyleft":
                results.append(("❌", "Nicht kompatibel"))
            else:
                results.append(("⚠️", "Unklare Kompatibilität – manuelle Prüfung nötig"))
        else:
            # Simplified rules for copyleft projects
            if t == "unknown":
                results.append(("⚠️", "Unklare Kompatibilität – manuelle Prüfung nötig"))
            else:
                results.append(("✅", "Kompatibel"))

    # Select best result
    order = {"✅": 3, "⚠️": 2, "❌": 1, "❓": 0}
    return max(results, key=lambda x: order[x[0]])


class OSSCheckerGUI(tb.Window):
    def __init__(self):
        super().__init__(themename="superhero")

        # --- basic window setup ---
        self.title("OSS Check mit CMake")
        self.geometry("980x620")
        self.resizable(False, False)

        self.selected_file = None
        self.libs = []

        # Fonts
        FONT_TITLE = ("Segoe UI", 24, "bold")
        FONT_SUBTITLE = ("Segoe UI", 12)
        FONT_NORMAL = ("Segoe UI", 11)

        # --- header ---
        ttk.Label(self, text="OSS Check mit CMake", font=FONT_TITLE).pack(pady=(20, 5))
        ttk.Label(self, text="Bibliotheks- und Versionsanalyse", font=FONT_SUBTITLE).pack(pady=(0, 20))

        # --- project license selection ---
        license_frame = ttk.Frame(self, padding=10)
        license_frame.pack(pady=(0, 10))

        ttk.Label(
            license_frame,
            text="Projektlizenz auswählen:",
            font=("Segoe UI", 11, "bold")
        ).pack(side="left", padx=(0, 10))

        # Load supported licenses
        licenses_path = Path(__file__).parent.parent / "data" / "licenses.json"
        if licenses_path.exists():
            with open(licenses_path, "r", encoding="utf-8") as f:
                supported_licenses = json.load(f).get("licenses", [])
        else:
            supported_licenses = ["MIT", "Apache-2.0", "GPL-3.0"]

        self.project_license = tk.StringVar()

        # Restore saved project license
        saved_license = load_project_license()
        if saved_license:
            self.project_license.set(saved_license)

        ttk.Combobox(
            license_frame,
            textvariable=self.project_license,
            values=supported_licenses,
            state="readonly",
            width=30
        ).pack(side="left")

        # Save project license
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

        # --- action buttons ---
        button_panel = ttk.Frame(self, padding=15)
        button_panel.pack()

        ttk.Button(
            button_panel,
            text="📁 Datei auswählen",
            bootstyle="secondary",
            width=20,
            command=self.select_cmake_file
        ).pack(side="left", padx=10)

        self.analyse_button = ttk.Button(
            button_panel,
            text="🟢 Analyse starten",
            bootstyle="success",
            width=20,
            command=self.run_analysis,
            state="disabled"
        )
        self.analyse_button.pack(side="left", padx=10)

        self.export_button = ttk.Button(
            button_panel,
            text="💾 Export",
            bootstyle="info",
            width=20,
            command=self.export_data,
            state="disabled"
        )
        self.export_button.pack(side="left", padx=10)

        ttk.Button(
            button_panel,
            text="❌ Beenden",
            bootstyle="danger-outline",
            width=20,
            command=self.destroy
        ).pack(side="left", padx=10)

        # --- status bar ---
        status_frame = ttk.Frame(self, padding=10, bootstyle="secondary")
        status_frame.pack(fill="x", padx=20, pady=10)

        status_center = ttk.Frame(status_frame)
        status_center.pack(anchor="center")


        # statustext
        self.status = ttk.Label(
            status_center,
            text="Status: Bereit",
            font=FONT_NORMAL,
        )
        self.status.pack(side="left")

        # spinner (Canvas)
        self.spinner_canvas = tk.Canvas(
            status_center,
            width=24,
            height=24,
            highlightthickness=0
        )
        self.spinner_canvas.pack(side="left", padx=(10, 0))
        self.spinner_canvas.pack_forget()

        # spinnerstate
        self._spinner_angle = 0
        self._spinner_job = None

        # --- result table ---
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
        self.table.column("explanation", width=250, anchor="center")

        self.table.pack(fill="both", expand=True)

    def select_cmake_file(self):
        # Open file dialog to select CMakeLists.txt
        path = filedialog.askopenfilename(
            title="CMakeLists.txt auswählen",
            filetypes=[("CMakeLists.txt", ".txt")]
        )

        if path:
            self.selected_file = Path(path)
            self.status.config(text=f"Datei ausgewählt: {path}")
            self.analyse_button.config(state="normal")
            self.export_button.config(state="disabled")

            # table reset
            self.libs = []
            self.table.delete(*self.table.get_children())
            self.status.config(text=f"Datei ausgewählt: {path} (bereit zur Analyse)")
            self.export_button.config(state="disabled")

            self._stop_spinner()

    def _start_spinner(self):
        self.spinner_canvas.pack(side="left", padx=(10, 0))
        self._spinner_angle = 0
        self._animate_spinner()

    def _animate_spinner(self):
        self.spinner_canvas.delete("all")

        
        self.spinner_canvas.create_arc(
            2, 2, 22, 22,
            start=self._spinner_angle,
            extent=270,
            style="arc",
            width=3
        )

        self._spinner_angle = (self._spinner_angle + 10) % 360
        self._spinner_job = self.after(40, self._animate_spinner)

    def _stop_spinner(self):
        if self._spinner_job:
            self.after_cancel(self._spinner_job)
            self._spinner_job = None
        self.spinner_canvas.delete("all")
        self.spinner_canvas.pack_forget()
        

    def run_analysis(self):
        # Parse dependencies and evaluate licenses
        if not self.selected_file:
            return

        project_license = self.project_license.get()
        if not project_license:
            messagebox.showwarning(
                "Projektlizenz fehlt",
                "Bitte zuerst eine Projektlizenz auswählen und speichern."
            )
            return


        self.export_button.config(state="disabled")
        self.analyse_button.config(state="disabled")
        self.table.delete(*self.table.get_children())

        self.status.config(text="Analyse läuft…")
        self._start_spinner()
        self.update_idletasks()

        threading.Thread(
            target=self._run_analysis_worker,
            args=(self.selected_file, project_license),
            daemon=True
        ).start()

    def _run_analysis_worker(self, selected_file: Path, project_license: str):
        try:
            libs = parse_Libs(selected_file)
            err = None
        except Exception as e:
            libs = []
            err = str(e)

        self.after(0, self._finish_analysis, libs, project_license, err)

    def _finish_analysis(self, libs, project_license: str, err: str | None):
        self._stop_spinner()
        self.analyse_button.config(state="normal")

        if err:
            messagebox.showerror("Analysefehler", f"Fehler während Analyse:\n{err}")
            self.status.config(text="Analyse fehlgeschlagen")
            return

        if not libs:
            messagebox.showerror("Analysefehler", "Analyse fehlgeschlagen")
            return

        # Check for missing license information
        if any(not lib.get("licenses") and not lib.get("license") for lib in libs):
            messagebox.showwarning(
                "Lizenzinformationen unvollständig",
                "Es konnten nicht alle Lizenzen abgerufen werden."
            )

        self.libs = libs

        for lib in libs:
            licenses = lib.get("licenses") or [lib.get("license")] if lib.get("license") else []
            license_text = ", ".join(licenses) if licenses else "Unbekannt"
            status, explanation = evaluate_compatibility(project_license, licenses)

            self.table.insert("", "end", values=(
                lib.get("name"),
                lib.get("version"),
                license_text,
                status,
                explanation
            ))

        self.status.config(text=f"Analyse abgeschlossen – {len(libs)} Bibliotheken gefunden")
        self.export_button.config(state="normal")

    def export_data(self):
        # Export results as JSON or PDF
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
                license_text = ", ".join(licenses) if licenses else "Unbekannt"
                c.drawString(40, y, f"{lib['name']} | {lib['version']} | {license_text}")
                y -= 15
            c.save()


if __name__ == "__main__":
    app = OSSCheckerGUI()
    app.mainloop()
