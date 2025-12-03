import tkinter as tk
from tkinter import messagebox
import mariadb


def connect_db():
    try:
        conn = mariadb.connect(
            host="localhost",
            user="root",
            password="root",
            database="meine_datenbank",
            port=3306
        )
        return conn
    except mariadb.Error as e:
        messagebox.showerror("Verbindungsfehler", f"Fehler: {e}")
        return None


# Abfrage ausführen
def fetch_data():
    selected_columns = []
    for col, var in checkboxes.items():
        if var.get():
            selected_columns.append(col)

    if not selected_columns:
        messagebox.showinfo("Info", "Bitte wähle mindestens eine Spalte aus.")
        return

    query = f"SELECT {', '.join(selected_columns)} FROM Kunden"
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute(query)
            rows = cursor.fetchall()
            output_text.delete(1.0, tk.END)  # Clear previous output
            for row in rows:
                output_text.insert(tk.END, f"{row}\n")
        except mariadb.Error as e:
            messagebox.showerror("Fehler", f"Fehler beim Abrufen: {e}")
        finally:
            cursor.close()
            conn.close()


# GUI erstellen
root = tk.Tk()
root.title("Kundendaten auswählen")

# Checkboxen für Spalten
columns = ["Vorname", "Nachname", "Geburtsdatum", "Email", "Telefonnummer", "PLZ"]
checkboxes = {}
for idx, col in enumerate(columns):
    var = tk.BooleanVar()
    cb = tk.Checkbutton(root, text=col, variable=var)
    cb.grid(row=idx, column=0, sticky="w")
    checkboxes[col] = var

# Abrufen-Button
btn = tk.Button(root, text="Abrufen", command=fetch_data)
btn.grid(row=0, column=1, padx=10)

# Textfeld für Ausgabe
output_text = tk.Text(root, height=15, width=50)
output_text.grid(row=len(columns), column=0, columnspan=2, pady=10)

root.mainloop()