import json
from pathlib import Path

# Pfad zur Konfigurationsdatei
CONFIG_FILE = Path(__file__).parent.parent / "data" / "config.json"

def save_project_license(license_name: str):
    """Speichert die ausgewählte Projektlizenz in config.json"""
    data = {"project_license": license_name}
    CONFIG_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(CONFIG_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)

def load_project_license() -> str | None:
    """Lädt die Projektlizenz aus config.json (falls vorhanden)"""
    if CONFIG_FILE.exists():
        with open(CONFIG_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data.get("project_license")
    return None
