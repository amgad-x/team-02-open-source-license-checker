# OSS Check mit CMake

## Projektziel
Das Ziel dieses Projekts ist die Entwicklung eines Tools zur Erkennung und Verwaltung von Open-Source-Bibliotheken in CMake-basierten Softwareprojekten.
Die Anwendung bietet eine grafische Benutzeroberfläche (GUI), mit der eine CMakeLists.txt-Datei eingelesen und die darin verwendeten Bibliotheken automatisch erkannt und angezeigt werden können.

Die erkannten Informationen zu den Bibliotheken (Name, Version und später Lizenzdaten) werden analysiert, in einer lokalen Datenstruktur gespeichert und können für weitere Schritte – wie Lizenzprüfung und Berichtserstellung – genutzt werden.

---

## Hauptfunktionen
GUI-basierte Analyse einer CMakeLists.txt-Datei

Manuelles Parsing zur Erkennung der verwendeten Bibliotheken und ihrer Versionen

Darstellung der Ergebnisse in einer übersichtlichen Tabelle (Tkinter-Widget)

Vorbereitung auf Lizenzanalyse über externe Quellen (SPDX / GitHub APIs)

Speicherung der Analyseergebnisse in JSON-Dateien (geplant)

---

## Anleitung zur Nutzung
1. Python installieren (falls noch nicht)

2. Projekt herunterladen

3. Benötigte Pakete installieren

4. CMakeList bereitstellen (Beispiel CMakeList im Projektordner vorhanden)

5. Programm über "Main.py" starten

---

## Requirements

1. Python 3.8 oder höher

2. Python-Bibliothek: ttkbootstrap ("pip install ttkbootstrap" im Terminal eingeben)

3. Standardmodule (bereits in Python enthalten): tkinter, pathlib, re


