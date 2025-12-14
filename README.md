# OSS Check mit CMake

OSS Check ist ein Python-basiertes Desktop-Tool zur automatischen Erkennung von
in CMake-Projekten verwendeten Bibliotheken.  
Die Anwendung bietet eine grafische Benutzeroberfläche (GUI), mit der eine
"CMakeLists.txt" eingelesen und die darin eingebundenen Bibliotheken erkannt und angezeigt werden.

---

## Projektziel

Ziel dieses Projekts ist die Entwicklung eines Tools, das Entwickler dabei unterstützt,
eingebundene Open-Source-Bibliotheken in CMake-Projekten transparent zu machen.

Der aktuelle Funktionsumfang umfasst:

- Erkennen von Bibliotheken in CMakeLists.txt
- Auslesen von Bibliotheksnamen
- Auslesen vorhandener Versionsangaben
- Anzeige der Ergebnisse in einer übersichtlichen Tabelle (GUI)

Zukünftig sollen Lizenzinformationen und weitere Analysefunktionen ergänzt werden.

---

## Systemanforderungen

- Python 3.10 oder höher  
- Windows, Linux oder macOS  

---

## Requirements

Installation der benötigten Bibliotheken: "ttkbootstrap" , "requests"

**Standardbibliotheken (bereits enthalten):**
- tkinter
- pathlib
- re

---

## Download & Installation

Projekt Klonen

"git clone https://gitlab.rz.htw-berlin.de/softwareentwicklungsprojekt/wise2025-26/team-02-open-source-license-checker-gfai-bvvi.git"

"cd team-02-open-source-license-checker-gfai-bvvi"

oder: 

ZIP herunterladen und entpacken.

---

## Virtuelle Umgebung einrichten

Windows: "py -m venv venv"
         "venv\Scripts\activate"

Linux/macOS: "python -m venv venv"
             "source venv/bin/activate"   

---

## Requirements installieren

pip install -r requirements.txt

---

## Nutzung

1. Virtuelle Umgebung aktivieren  

2. Programm starten: "python main.py"

3. Im GUI:
- "Datei auswählen" klicken  
- eine "CMakeLists.txt" wählen  
- die extrahierten Bibliotheken erscheinen automatisch in der Tabelle  

---

## Geplante Erweiterungen

- Automatische Lizenzabfragen über externe APIs (Libraries.io/GitHub)
- Lizenzkompatibilität prüfen
- Speicherung der Analyse in JSON-Dateien  
- Export als CSV oder PDF  

---

## Lizenz

Dieses Projekt verwendet die MIT-Lizenz.  
Es darf frei verwendet, verändert und erweitert werden.






