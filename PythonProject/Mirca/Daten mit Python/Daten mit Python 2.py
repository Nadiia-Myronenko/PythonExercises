# Aufgabe 2
new_row = ['6', 'Nadiia', 'Myronenko', 'IT', '1985-01-24', 'nadiia@example.com']
try:
    with open(file_name, 'a', newline='') as csvfile:
        csv_writer=csv.writer(csvfile)
        csv_writer.writerow(new_row)
    print(f"Die Zeile wurde erfolgreich hinzugefügt zu{file_name}")
except FileNotFoundError:
    print(f"Fehler: Datei {file_name} ist nicht gefunden.")
except Exception as e:
    print(f"Fehler: {e}")

