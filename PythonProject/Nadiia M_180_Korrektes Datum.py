
# Korrektes Datum

"""
Die Meyer GmbH benötigt ein Modul,
das ein beliebiges Datum auf Korrektheit prüft.
Ist das zu prüfende Datum korrekt,
so ist die Variable datok auf 1, andernfalls auf 0
zu setzen.

Beispiele:

29.02.1999 - datok: 0
29.02.2000 - datok: 1
13.05.2000 - datok: 1
32.05.2000 - datok: 0
24.13.2000 - datok: 0

Für die Jahre gilt: jahr > 1900 UND jahr < 2100
"""
from operator import truediv

# Datum:
tag = 24
monat = 13
jahr = 2000


# Überprüfung, ob der Tag richtig ist
monaten31 = [1, 3, 5, 7, 8, 10, 12]

monaten30 = [4, 6, 9, 11]

jahren29 =[]
for hoch_jahr in range(1904,2097,12):
    jahren29.append(hoch_jahr)

if monat in monaten31 and tag <=31:
    tagok = True
elif monat in monaten30 and tag <=30:
    tagok = True
elif monat == 2 and jahr in jahren29 and tag <=29:
    tagok = True
elif monat == 2 and jahr not in jahren29 and tag <=28:
    tagok = True
else:
    tagok = False

# Überprüfung, ob der Monat richtig ist
if 1<= monat <=12:
    monok = True
else:
    monok = False

# Überprüfung, ob der Jahr richtig ist
if 1900 < jahr < 2100:
    jahrok = True
else:
    jahrok = False

# Überprüfung, ob das ganze Datum richtig ist
if tagok == True and monok == True and jahrok == True:
    datok = 1
else:
    datok = 0
print(datok)