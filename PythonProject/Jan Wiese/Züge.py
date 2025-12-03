waggons = [] #leere Liste

# objekte = [1, 'zwei', True, zahlen]
# print('Objekte', objekte) - Es gibt in Python aber in Java geht so nicht.

class Zug:
    def __init__(self, triebwagen, waggons):
        self.triebwagen = triebwagen
        if len(waggons) <= 20:
            self.waggons = waggons
    def waggonHinzufügen(self, waggon):
        if len(waggons) < 20:
            self.waggons.append(waggon)

class Triebwagen:
    pass

class Waggon:
    pass

class Diesel_Lok(Triebwagen):
    pass

class E_Lok:
    pass

class Waggon:
    pass

class Güterwaggon(Waggon):
    pass

class Abteil:
    pass

class Personenwaggon(Waggon):
    def __init__(self, listeVonAbteilen):
        if len(listeVonAbteilen) <=10:
            self.abteile = listeVonAbteilen

    def abteilHinzugügen(self, abteil):
        if len(self.abteile) < 10:
            self.abteile.append(abteil) # +Abteil


class Speisewagen(Waggon):
    pass

# Hauptprogramm:
triebwagen = E_Lok()
güterwaggon1 = Güterwaggon()
güterwaggon2 = Güterwaggon()
speisewagen = Speisewagen()
abteil1 = Abteil()
abteil2 = Abteil()
abteil3 = Abteil()
listeVonAbteilen1 = [abteil1, abteil2, abteil3]
personenwaggon1 = Personenwaggon(listeVonAbteilen1)
personenwaggon2 = Personenwaggon(listeVonAbteilen1)
personenwaggon3 = Personenwaggon(listeVonAbteilen1)
waggons = [güterwaggon1, güterwaggon2, speisewagen, personenwaggon1, personenwaggon2, personenwaggon3]
meinZug = Zug(triebwagen, waggons)

print(meinZug)