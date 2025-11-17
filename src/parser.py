from pathlib import Path

cmakeliste = Path("CMakeLists.txt")
print("Gefundene Datei:", cmakeliste)
print("Existiert die Datei?", cmakeliste.exists())

inhalt = cmakeliste.read_text(encoding="utf-8")
allezeilen = inhalt.splitlines()

for i, zeile in enumerate(allezeilen):
    cleanzeile = zeile.strip()

    if "target_link_libraries" in cleanzeile:
        print(f"Block gefunden in Zeile {i+1}: {cleanzeile}")

        # Block einsammeln
        block = []
        block.append(cleanzeile)

        j = i + 1
        while j < len(allezeilen):
            nächstzeile = allezeilen[j].strip()

            # Fall 1: Zeile ist nur ")" 
            if nächstzeile == ")":
                break

            # Fall 2: ")" hängt am Ende der Zeile
            if nächstzeile.endswith(")"):
                # Bibliothekszeile ohne ")" speichern
                sauberezeile = nächstzeile[:-1].strip()

                if sauberezeile:
                    block.append(sauberezeile)
                break  # Block hier beenden

            # Fall 3: normale Zeile 
            block.append(nächstzeile)

            j += 1


        # --- HIER: Bibliotheken extrahieren ---
        bibliotheken = []

        for blockzeile in block:
            worte = blockzeile.split()

            # 1. Startzeile ignorieren
            if "target_link_libraries" in blockzeile:
                continue

            # 2. Ende ignorieren
            if blockzeile == ")":
                continue

            # 3. PUBLIC / PRIVATE / INTERFACE
            if len(worte) == 2:
                bibliotheken.append(worte[1])

            # 4. Nur Bibliotheken ohne PUBLIC/PRIVATE
            elif len(worte) == 1:
                bibliotheken.append(worte[0])

        print("Bibliotheken:", bibliotheken)
        print()

