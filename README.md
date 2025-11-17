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

Speicherung der Analyseergebnisse in JSON- oder SQLite-Dateien (geplant)


