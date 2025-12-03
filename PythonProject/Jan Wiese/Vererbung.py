# Erstelle eine Klasse Tier, die eine Methode fressen() hat, die "Das Tier frisst" ausgibt.
# Erstelle eine abgeleitete Klasse Katze, die von Tier erbt,
# und füge eine Methode miauen() hinzu.
# Erstelle ein Objekt der Klasse Katze und rufe beide Methoden auf.

# Basisklasse
class Tier:
    # Zustand:
    def __init__(self, art):  # Konstruktor von Tier wird an die Katze vererbt
        self.art = art  # Eigenschaft von Tier ist art und wird vererbt

    # Verhalten:
    def fressen(self):  # Methode fressen wird auch vererbt
        print("Das Tier frisst.")


# Unterklasse
class Katze(Tier):  # Die Katze >>ist ein<< Tier, denn sie erbt von Tier
    def miauen(self):
        print("Die Katze sagt Miau.")


minz = Katze("Säugetier")  # minz ist ein Objekt der Klasse Katze
# Säugetier ist die art, die an geerbten Kontruktor von Tier übergeben wird
minz.fressen()  # Methode fressen, geerbt von der Basisklasse Tier, wird ausgeführt
minz.miauen()  # Methode miauen der Klasse Katze wird ausgeführt
print(minz.art)  # Die Art ist Säugetier (siehe Konstruktoraufruf)