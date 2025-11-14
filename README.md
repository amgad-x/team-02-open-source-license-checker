# OSS Check mit CMake

## Projektziel
Das Ziel dieses Projekts ist die Entwicklung einer grafischen Anwendung zur Erkennung und Analyse von Open-Source-Lizenzen in CMake-basierten Softwareprojekten.  
Das Tool erkennt automatisch alle Bibliotheken, die in einem CMake-Projekt eingebunden sind, prüft deren Lizenzen mithilfe einer SQLite-Datenbank und erstellt anschließend Berichte (HTML / JSON).

---

## Hauptfunktionen
- Automatische Erkennung von Bibliotheken aus CMake (mittels File API)
- SQLite-Datenbank mit Lizenzinformationen
- Anzeige und Verwaltung der Lizenzdaten in der GUI
- Starten des Lizenz-Scans direkt aus der Anwendung
- Generierung von JSON- und HTML-Berichten
- Prüfung der Lizenzkompatibilität
- Lokale Nutzung ohne Internetverbindung


