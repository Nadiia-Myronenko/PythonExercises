
# Honky-Tonk

# Simuliere das Spiel Honky-Tonk.
# Bei diesem Spiel bezahlt der Spieler pro Runde einen Euro als Einsatz.
# Er darf nun drei Würfel werfen.
# Zeigt mindestens ein Würfel eine sechs,
# so erhält er zunächst den Einsatz zurück.
# Zudem erhält er für jede geworfene Sechs
# einen Euro als Gewinn ausbezahlt.
# Liegt keine Sechs, so verliert er den Einsatz.
# Starte mit einem Kapital von 1000 Euro und simuliere 1000 Runden.

from random import randint

kapital = 1000 #euro
einsatz = 0
# 1000 Runden
gewinn = 0
print('*** Honky-Tonk ***')
for runde in range(1, 1001):
    print('Runde N' + str(runde))
    sechsenanzahl = 0
    for wurf in range(1, 4):
        zahl = randint(1, 6)
        print('Würfel N'+ str(wurf) + ' -> ' + str(zahl))
        if zahl == 6:
            sechsenanzahl = sechsenanzahl + 1
    print('Sechzenanzahl in der Runde ', sechsenanzahl)
    print('Du bekommst + ' + str(sechsenanzahl) + ' Euro zu deinem Gewinn')
    if sechsenanzahl < 1:
        einsatz = einsatz + 1
        print('Du musst Einsatz 1Euro bezahlen, weil du in dieser Runde kein 6 hast.')
    else:
        print('Du musst für diese Runde nichts bezahlen, weil du mindestens ein 6 hast.')
    gewinn = gewinn + sechsenanzahl
    print('Dein Kapital ist jetzt ' + str(kapital + gewinn - einsatz) + ' Euro')
    print('---------------------------------------------------------------------')
print('---------------------------------------------------------------------')
print('ENDE DES SPIELS')
print('Dein Kapital am Anfang war ' + str(kapital) + ' Euro')
print('Deine ganze Einsatzzahlung ist ' + str(einsatz) + ' Euro')
print('Dein Gewinn ist ' + str(gewinn) + 'Euro')
print('Dein Kapital ist jetzt ' + str(kapital + gewinn - einsatz) + ' Euro')
