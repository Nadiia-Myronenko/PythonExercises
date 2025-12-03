
# Nettopreis

"""
Schreibe eine Funktion zum Berechnen des Nettopreises.
Dieser Funktion soll der Bruttopreis übergeben werden
und sie soll den Nettopreis zurückgeben.
Der Mehrwertsteuersatz soll als zweiter Parameter
übergeben werden können.
Der Standardwert des Mehrwertsteuersatzes soll 19 sein.

Teste die Funktion:
print(berechne_netto(119))     # 100.0
print(berechne_netto(107, 7))  # 100.0
"""
def nettopreis(bruttopreis, mehrwertsteuersatz=19):
    netto = bruttopreis / (1 + mehrwertsteuersatz/100)
    print('Bruttopreis ist', bruttopreis, 'euro')
    return netto


print('Nettopreis ist', nettopreis(119), 'euro')
print('Nettopreis ist', nettopreis(107, 7), 'euro')