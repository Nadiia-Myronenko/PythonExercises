
# Potenzen von zwei
#
# Schreibe ein Programm, das alle Potenzen von 2 ausgibt
# deren Ergebnis kleiner als 10.000 ist.
# Hilfsmittel: Schleife, **
#
# Zusatz: Die Ausgabe soll folgendermaßen aussehen:
# 2 ** 0 = 1
# 2 ** 1 = 2
# 2 ** 2 = 4
# 2 ** 3 = 8
# 2 ** 4 = 16
# 2 ** 5 = 32
# 2 ** 6 = 64
# ...
i = 0
ergeb = 1
while ergeb < 10000:
    print('2 hoch ' + str(i) + ' ist ' + str(ergeb))
    i +=1
    ergeb = 2 ** i

#vom Lehrer:


zahl = 2
exponent=0
ergebnis =0

while True:
    ergebnis = zahl ** exponent

    if ergebnis >=10000:
        break
    print(zahl, '**', exponent, '=', ergebnis)
    exponent = exponent + 1