import json

with open("MitarbeiterListe.json", "r", encoding="utf-8") as f:
    daten = json.load(f)
for mitarbeiter in daten:
    print(mitarbeiter["Vorname"])
"""***
with open("MitarbeiterListe.json", "r") as f:
    inhalt = f.read()
    print(inhalt)
***"""