# Zwei Zahlen Vergleichen
# Schreibe ein Programm, das testet und ausgibt,
# Die beiden Zahlen sollen zufällig erzeugt werden

from random import randint

zahl1 = randint(0,9)
zahl2 = randint(0, 9)
print('Die erste Zahl ist ', zahl1)
print('Die zweite Zahl ist ', zahl2)
if zahl1 == zahl2:
    print('Die Zahlen sind gleich!')
elif zahl1 > zahl2:
    print('Die erste Zahl ist größer!')
else:
    print('Die erste Zahl ist kleiner!')
