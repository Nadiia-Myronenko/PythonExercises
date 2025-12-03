# Quadratzahlen

"""
Schreibe ein Skript, welches alle Quadratzahlen von natürlichen
Zahlen (1, 2, 3, ...) ausgibt, die kleiner als 100 sind.
(Die Quadratzahlen sollen kleiner 100 sein!)

Zusatz: Gib auch die Anzahl der gefundenen Quadratzahlen aus
"""

i=1
quadratzahl = 1
while True:
    quadratzahl = i ** 2
    if quadratzahl >=100:
        break
    print(i, 'hoch 2 =', quadratzahl)
    i+=1