# Zahlenreihen

# Schaue, welche der 12 Aufgaben du schon lösen kannst.
# Je mehr, desto besser, aber es müssen nicht alle sein.
'''
for zahl1 in range(10):
    print(zahl1, end = ' ')
'''

# 1. Schreibe eine Schleife, die Folgendes ausgibt:
# 1 2 3 4 5
for zahl1 in range(1, 6):
    print(zahl1, end = ' ')
print()

# 2. Schreibe eine Schleife, die Folgendes ausgibt:
# 100 90 80 70 60 50 40 30 20 10
for zahl1 in range(100, 0, -10):
    print(zahl1, end = ' ')
print()
# 3. Schreibe eine Schleife, die Folgendes ausgibt:
# 2000 3000 4000 5000 6000
for zahl1 in range(2000, 7000, 1000):
    print(zahl1, end = ' ')
print()

# 4. Schreibe eine Schleife, die Folgendes ausgibt:
# 13 17 21 25 29
for zahl1 in range(13, 33, 4):
    print(zahl1, end = ' ')
print()

# 5. Schreibe eine Schleife, die Folgendes ausgibt:
# 2.0 1.5 1.0 0.5 0.0 -0.5 -1.0
for zahl1 in range(4, -3, -1):
    print(zahl1/2, end = ' ')
print()

# 6. Schreibe eine Schleife, die Folgendes ausgibt:
# 1.0 2.2 3.4 4.6 5.8 7.0 8.2 9.4
for zahl1 in range(10, 106, 12):
    print(zahl1/10, end = ' ')
print()

# 7. Schreibe eine Schleife, die Folgendes ausgibt:
# Beachte: die 7 fehlt!
# 1 2 3 4 5 6 8 9 10
for zahl1 in range(1, 11):
    if zahl1 != 7:
        print(zahl1, end = ' ')
print()

# 8. Schreibe eine Schleife, die Folgendes ausgibt:
# Beachte: die 25 und die 41 fehlen!
# 13 17 21 29 33 37 45
for zahl1 in range(13, 49, 4):
    if zahl1 != 25 and zahl1 != 41:
        print(zahl1, end = ' ')
print()

# 9. Schreibe eine Schleife, die Folgendes ausgibt:
# Z5 Z7 Z9 Z11 Z13
for zahl1 in range(5, 15, 2):
    print('Z' + str(zahl1), end = ' ')
print()

# 10. Schreibe eine Schleife, die Folgendes ausgibt:
# a2b3 a12b13 a22b23
for zahl1 in range(2,32, 10):
    zahl2 = zahl1 + 1
    print('a' + str(zahl1) + 'b' + str(zahl2), end = ' ')
print()

# 11. Schreibe eine Schleife,
# die alle Zahlen von 1 bis 20 addiert
# und danach das Endergebnis ausgibt.

s = 0
for zahl in range(1,21, 1):
    print(zahl, end = ' ')
    s = s + zahl
print('Die Summe von allen diesen Zahlen ist ->', s)

# 12. Schreibe EINE Schleife, die Folgendes ausgibt:
# 1 2 3 4 5 4 3 2 1
for zahl in range(1, 10):
    if zahl <=5:
        print(zahl, end = ' ')
    else:
        print(10-zahl, end = ' ')
print()