# Schreibe ein Python-Programm mit einer grafischen Benutzeroberfläche (GUI):

##################################################
#    Eingabe in Celsius:  ____________ Grad C    #          <- Eingabefeld
#                    Umrechnung                  #          <- Button
#    Ergebnis in Fahrenheit:     XXX   Grad F    #          <- Ausgabelabel
##################################################

# Definiere das Fenster so breit und so hoch, dass der Titel sowie die Ein- und Ausgaben sichtbar sind.
# Titel: "Umrechnung von Celsius in Fahrenheit"

# Eingabefeld (Entry) zum Eingeben des Celsius-Wertes
# Button zum Starten der Umrechnung
# Ausgabelabel für die Ausgabe des Fahrenheit-Wertes

# Nutze für die korrekte Platzierung der Elemente den grid-Manager.

# Schreibe eine Funktion, die Beim Buttonclick aufgerufen wird, und die Ausgabe berechnet und anzeigt.

# Starte die mainloop # Endlosschleife, die für die korrekte Ausführung sorgt

# Versuche, das Fenster in der Mitte des Bildschirms zu platzieren.

# import tkinter
from tkinter import *
#from tkinter import ttk

def umrechnen():
    #Formel: F=C * 9/5 + 32
    #fenster.destroy() -für schließenButton
    fahrenheit = str(float(eingabefeld.get()) * 9/5 + 32)
    ausgabeFahrengeht.config(text = fahrenheit + ' Grad F')

fenster = Tk()
fenster.title('Ein Fenster mit Button')
fenster.wm_geometry('400x200+2650+400')
#'350x200+1920+200' Breite 350Px. Höhe 200Px. Versetzt nach rechts um 1920px und nach unten um 200Px

eingabelabel = Label(fenster, text = 'Eingabe in Celsius:')
eingabelabel.grid(row=0, column=0, padx=10, pady=10, sticky ='w')
eingabefeld = Entry(fenster)
eingabefeld.grid(row=0, column=1)
umrechenButton = Button(fenster, text = 'Umrechnen', command = umrechnen)
umrechenButton.grid(row=1, column = 1, pady=25, sticky = 'w')
ausgabelabel = Label(fenster, text = 'Ergebnis in Fahrenheit:')
ausgabelabel.grid(row=2, column=0, padx = 10)
ausgabeFahrengeht = Label(fenster, text = 'XXX Grad F')
ausgabeFahrengeht.grid(row=2, column=1, sticky = 'w')


fenster.mainloop()

