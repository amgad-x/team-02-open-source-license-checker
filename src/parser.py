from pathlib import Path
import re
from license_checker import get_license_for_library


def parse_Libs(path: Path):
    """
    Extracts find_package() calls from a CMakeLists.txt file.

    Returns:
    A list of dictionaries containing:
    - name
    - version
    - license (initially None)
    """

    if not path.exists():
        return []

    text = path.read_text(encoding="utf-8")

    pattern = re.compile(
        r"find_package"
        r"\s*\("
        r"\s*(?P<name>[A-Za-z0-9_]+)\s*"
        r"(?:(?P<version>[0-9]+\.[0-9]+(?:\.[0-9]+)?)\b)?"
        r"(?:[^)]*)\)",
        re.IGNORECASE | re.DOTALL
    )

    found_libs = []
    seen = set()

    for match in pattern.finditer(text):
        name = match.group("name")
        version = match.group("version") or ""

        if name not in seen:
            seen.add(name)

            license_value = get_license_for_library(name)

            
            if isinstance(license_value, str) and license_value.strip():
                licenses = re.split(r"\s*(?:OR|/|\|)\s*", license_value.strip())
                licenses = [l.strip() for l in licenses if l.strip()]
            else:
                licenses = []

            found_libs.append({
                "name": name,
                "version": version,
                "license": license_value,   
                "licenses": licenses       
            })

    return found_libs
