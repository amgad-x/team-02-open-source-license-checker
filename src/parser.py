from pathlib import Path
import re

def parse_Libs(pfad: Path):     # Extrahiert externe Pakete + Version aus find_package().
    

    if not pfad.exists():
        return []

    text = pfad.read_text(encoding="utf-8")

    # Regex fängt ab:
    # find_package(  Paketname  (Version falls vorhanden)
    muster = re.compile(
        r"find_package\s*\(\s*"           # findet "find_package"
        r"([A-Za-z0-9_]+)"                # findet Bibliotheksname
        r"(?:\s+([0-9]+\.[0-9]+(?:\.[0-9]+)?))?"  # findet Version der Bibliothek falls vorhanden
        , re.IGNORECASE
    )

    ergebnisse = []
    libliste = set()

    for match in re.finditer(muster, text):
        lib = match.group(1)
        ver = match.group(2) if match.group(2) else ""

        # Nur einmal
        if lib not in libliste:
            libliste.add(lib)
            ergebnisse.append((lib, ver))

    return ergebnisse
