from pathlib import Path
import re
from license_checker import get_license_for_library


def parse_Libs(pfad: Path):
    """
    Extrahiert find_package()-Aufrufe aus CMakeLists.txt
    Rückgabe:
    Liste von Dictionaries mit:
    - name
    - version
    - license (vorerst None)
    """

    if not pfad.exists():
        return []

    text = pfad.read_text(encoding="utf-8")

    muster = re.compile(
        r"find_package"
        r"\s*\("
        r"\s*(?P<name>[A-Za-z0-9_]+)\s*"
        r"(?:(?P<version>[0-9]+\.[0-9]+(?:\.[0-9]+)?)\b)?"
        r"(?:[^)]*)\)",
        re.IGNORECASE | re.DOTALL
    )

    gefundene = []
    schon_da = set()

    for match in muster.finditer(text):
        name = match.group("name")
        version = match.group("version") or ""

        if name not in schon_da:
            schon_da.add(name)

            license_value = get_license_for_library(name)

            gefundene.append({
                "name": name,
                "version": version,
                "license": license_value
            })

    return gefundene
