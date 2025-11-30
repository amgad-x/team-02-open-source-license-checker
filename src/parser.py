from pathlib import Path
import re

def parse_Libs(pfad: Path):
 
    "Extrahiert aus allen find_package()-Aufrufen"
    "NUR: (Bibliotheksname, Version)"
    


    if not pfad.exists():
        return []

    text = pfad.read_text(encoding="utf-8")

    # Mustererkennung
    muster = re.compile(
        r"find_package"                                        # Befehl
        r"\s*\("                                               # "("
        r"\s*(?P<name>[A-Za-z0-9_]+)\s*"                       # Bibliothekname
        r"(?:(?P<version>[0-9]+\.[0-9]+(?:\.[0-9]+)?)\b)?"     # Version (Falls vorhanden)
        r"(?:[^)]*)\)",                                        # Rest ignorieren bis ")"
        re.IGNORECASE | re.DOTALL
    )

    gefundene = []
    schon_da = set()

    for match in muster.finditer(text):
        name = match.group("name")
        version = match.group("version") or ""

        # Duplikate verhindern
        if name not in schon_da:
            schon_da.add(name)
            gefundene.append((name, version))

    return gefundene
