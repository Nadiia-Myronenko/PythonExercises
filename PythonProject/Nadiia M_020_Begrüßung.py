# Begrüßung

# Es soll eine Begrüßung in Abhängigkeit zur Uhrzeit ausgegeben werden.

# Zwischen 22Uhr und 5Uhr: Gute Nacht
# Vor 11Uhr: Guten Morgen
# Vor 15Uhr: Mahlzeit
# Vor 18Uhr: Guten Nachmittag
# Vor 22Uhr: Guten Abend

# Benutze zum Testen randint(0, 23),
# um eine Zahl von 0 bis 23 zuerzeugen.
from random import randint
uhrzeit = randint(0, 23)
print('Uhrzeit ->', uhrzeit, 'Uhr')
if uhrzeit < 11 and uhrzeit > 5:
    print('Guten Morgen')
elif uhrzeit < 15 and uhrzeit > 5:
    print('Mahlzeit')
elif uhrzeit < 18 and uhrzeit > 5:
    print('Guten Nachmittag')
elif uhrzeit < 22 and uhrzeit > 5:
    print('Guten Abend')
else:
    print('Entschuldigung, ich schlafe ...zzZZZ')

