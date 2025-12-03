from dotenv import load_dotenv
import os
import mariadb

load_dotenv()

try:
    connection = mariadb.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME"),
        port=int(os.getenv("DB_PORT"))
    )
    print("Verbindung erfolgreich!")
except mariadb.Error as err:
    print(f"Fehler: {err}")