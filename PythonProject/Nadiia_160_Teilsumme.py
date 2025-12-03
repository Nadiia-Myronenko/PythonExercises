
# Teilersumme

"""
Schreibe eine Funktion, die überprüft, ob bei einer Zahl
die Summe aller Teiler kleiner als die Zahl ist.
Die Zahl selber soll hierbei nicht zu den Teilern zählen.

Bei 81 würde True zurückgegeben werden, da
1 + 3 + 9 + 27 = 40
und 40 < 81

Bei 80 würde False zurückgegeben werden, da
1 + 2 + 4 + 5 + 8 + 10 + 16 + 20 + 40 = 106
und 106 > 80
"""
# Funktion definieren
def teilersumme(zahl):
    print('Sie haben die Zahl', zahl, 'angegeben')
    print('Alle Teile der Zahl:')
    summe = 0
    for i in range(1, zahl): # alle Teile der Zahl
        if zahl % i ==0:
            print(i, end=' ')
            summe =summe + i
    print()
    print('Summe von Teilen:', summe)
    if summe < zahl:
        print('Die Summe aller Teiler ist kleiner als die Zahl.')
    else:
        print('Die Summe aller Teiler ist nicht kleiner als die Zahl.')


# Funktion anrufen
teilersumme(81)
teilersumme(80)