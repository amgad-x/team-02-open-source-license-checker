import requests
from config import API_KEY

BASE_URL = "https://libraries.io/api"

def fetch_license(package_name: str) -> str | None:
    url = f"{BASE_URL}/search"
    params = {
        "q": package_name,
        "api_key": API_KEY
    }

    try:
        response = requests.get(url, params=params, timeout=10)
    except requests.RequestException:
        return None

    if response.status_code != 200:
        return None

    results = response.json()

    # 🔴 WICHTIG: nicht nur erstes Ergebnis nehmen
    for item in results:
        licenses = item.get("normalized_licenses")
        if licenses:
            return ", ".join(licenses)

        licenses = item.get("licenses")
        if licenses:
            return ", ".join(licenses)

        license_single = item.get("license")
        if license_single:
            return license_single

    return None

