# Basisklasse
class Tier:
    # Zustand:
    def __init__(self, tierart):  # Konstruktor von Tier wird an die Katze vererbt
        self.art = tierart  # Eigenschaft von Tier ist art und wird vererbt

    # Verhalten:
    def friss(self):  # Methode fressen wird auch vererbt
        print("Das Tier frisst.")

class Hund (Tier):  # Der Hund >>ist ein<< Tier, denn sie erbt von Tier
    def __init__(self, rasseDesHundes): # Die Signatur ist die Parameterliste
        self.rasse = rasseDesHundes       #Instanz-Atribut

    def apportiere(self):
        print("Das Tier apportiert.")

class Vogel(Tier): # Der Vogel >>ist ein<< Tier, denn sie erbt von Tier
    def __init__(self, tierart,kannFliegen): # kannFliegen ist der Parameter
        super().__init__(tierart)            # tierart wird an den _Konstruktor der Superklasse(Tier) übergeben
        self.kannFliegen = kannFliegen

    def legeEi(self):  # Methode fressen wird auch vererbt
        print("Das Tier legt Ei.")

bello = Hund('Spitz')
print(bello.rasse)
bello.friss()

zazu = Vogel('Kakadu',True)
print(zazu.art)