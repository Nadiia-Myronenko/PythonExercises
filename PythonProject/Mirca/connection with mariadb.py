import mariadb # vorher über das Terminal (unten links klicken) mit „pip install mariadb“ installieren

try:
    connection = mariadb.connect(
        host="localhost", # Ändere das hier nicht
        user="root",
        password="root", # Dein Passwort
        database="meine_datenbank", # Dein Datenbankname
        port=3306
    )
    print("Verbindung erfolgreich!")
    cursor = connection.cursor()
    query = "SELECT Vorname, Nachname FROM Kunden"
    cursor.execute(query)
    kunden = cursor.fetchall()
    for kunde in kunden:
        print(kunde[0], kunde[1])
    cursor.close()
    connection.close() # Achtung! Die Verbindung schließen, wenn ihr sie nicht mehr braucht! connection.close() also immer am Ende!
except mariadb.Error as err:
    print(f"Fehler: {err}")