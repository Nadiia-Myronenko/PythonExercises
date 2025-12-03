class Fahrzeug:
    def fahren(self):
        print("Das Fahrzeug fährt.")


class Auto:
    def fahren(Fahrzeug):
        print("Das Auto fährt.")


class Motorrad:
    def fahren(Fahrzeug):
        print("Das Motorrad fährt.")


# Die Funktion bewegen
def bewegen(fahrzeug):
    fahrzeug.fahren()


# Objekte erzeugen
mein_fahrzeug = Fahrzeug()
mein_auto = Auto()
mein_motorrad = Motorrad()

# Funktion testen
bewegen(mein_fahrzeug)
bewegen(mein_auto)
bewegen(mein_motorrad)