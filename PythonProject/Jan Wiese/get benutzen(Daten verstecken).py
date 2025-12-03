# Verwende den Konstruktor __init__,
# um den Namen und das Alter des Hundes beim Erstellen des Objekts zu definieren.
# Gib den Namen und das Alter des Hundes aus.

class Hund:
    def __init__(self, nameDesHundes, alterDesHundes):  # Konstruktor: heißt in Python immer __init__
        # schreibt übergebenen Werte in die Attribute
        self.name = nameDesHundes  # name des Objekts wird nameDesHundes
        self.__alter = alterDesHundes  # Dem alter des Objekts wird der Wert von alterDesHundes
        #    zugewiesen
        # Das funktioniert innerhalb der Klasse,
        # obwohl __alter als privat gekennzeichnet ist

    def getAlter(self):  # Die Methode ist öffentlich, jeder kann zugreifen
        return self.__alter  # und sie liefert das private Alter des Hundes

    def setAlter(self, dasNeueAlter):  # Ein Setter ändert den Wert eines (privaten) Attributs
        self.__alter = dasNeueAlter

    def bellen(self):
        print("Wuff!")


hundVonObelix = Hund("Idefix", 3)  # Die gewünschten Eigenschaften (name und alter) werden dem Kontruktor übergeben
# Der Parameter self des Kontruktors (__init__) bekommt automatisch das neue Objekt
#      (hundVonObelix)
print(hundVonObelix.name)
# print(hundVonObelix.__alter)             # zwei Unterstriche am Anfang bedeuten: privat
# die private Eigenschaft ist nicht sichtbar
# Fehlermeldung: 'Hund' object has no attribute '__alter'

print("Das Alter von Idefix ist", hundVonObelix.getAlter())  # Aber ich kann den Getter nutzen
hundVonObelix.setAlter(5)  # Schreibt das neue Alter in das (private) Attribut
print("Das Alter von Idefix ist", hundVonObelix.getAlter())  # Aber ich kann den Getter nutzen

hundVonObelix.bellen()

hundVonJan = Hund("Stoppel", 5)  # Die gewünschten Eigenschaften (name und alter) werden dem Kontruktor übergeben
print(hundVonJan.name)