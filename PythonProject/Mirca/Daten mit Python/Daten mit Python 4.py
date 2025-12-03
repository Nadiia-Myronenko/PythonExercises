import json

def add_mitarbeiter(file_path, new_employee):
    """
    Fügt einen neuen Mitarbeiter zu einer JSON-Datei hinzu.

    Args:
        file_path (str): Der Pfad zur JSON-Datei.
        new_employee (dict): Das neue Mitarbeiterobjekt, das hinzugefügt werden soll.
    """
    try:
        with open(file_path, 'r') as f:
            data = json.load(f)  # JSON-Daten laden
    except FileNotFoundError:
        data = []  # Wenn die Datei nicht existiert, starte mit einer leeren Liste

    if isinstance(data, list):
        data.append(new_employee)  # Füge den neuen Mitarbeiter hinzu
    else:
        print("Fehler: Die JSON-Datei enthält kein gültiges Array.")
        return

    with open(file_path, 'w') as f:
        json.dump(data, f, indent=4)  # Aktualisierte Daten zurückschreiben

# Beispielanwendung
file_path = 'MitarbeiterListe.json'
new_employee_data = {
"ID": 6,
"Vorname": "Nadiia",
"Nachname": "Musterfrau",
"Abteilung": "IT",
"Geburtsdatum": "1985-01-24",
"Email": "nm@example.com"
}
add_mitarbeiter(file_path, new_employee_data)
print(f"Neuer Mitarbeiter zu {file_path} hinzugefügt.")