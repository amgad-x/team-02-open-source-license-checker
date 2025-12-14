from api.libraries_io import fetch_license

def get_license_for_library(library_name: str):
    """
    Ermittelt die Lizenz einer Bibliothek über die Libraries.io API.
    Gibt einen Lizenz-String oder None zurück.
    """
    return fetch_license(library_name)
