
# Portokosten

"""
Die Portokosten (Versandkosten) sind wie folgt festgelegt:
 0 - 39.99 € Bestellwert kosten 3.99 € Porto
40 - 69.99 € Bestellwert kosten 2.99 € Porto
70 - 99.99 € Bestellwert kosten 1.99 € Porto
ab 100 € ist portofrei

Es soll eine Zufallszahl (bestellwert)
von 1.00 - 130.00 erzeugt werden (z.B. 40.47, 123.78)

Dann soll ermittelt werden,
wie hoch die entsprechenden Portokosten sind.
Am Ende sollen der Bestellwert, die Portokosten
und der Gesamtbetrag ausgegeben werden.
"""
from random import randint

bestellwert = randint(100,13000) / 100

print('Bestellwert ->', bestellwert, '€')

if 0 <= bestellwert <= 39.99:
    portokosten = 3.99
elif 40 <= bestellwert <= 69.99:
    portokosten = 2.99
elif 70 <= bestellwert <= 99.99:
    portokosten = 2.99
elif bestellwert >= 100:
    portokosten = 0
else:
    print('Etwas ist schief gegangen')

print('Entsprechende Portokosten ->', portokosten, '€')

gesamtbetrag = round(bestellwert + portokosten, 2)
print('Gesamtbetrag ->', gesamtbetrag, '€')
