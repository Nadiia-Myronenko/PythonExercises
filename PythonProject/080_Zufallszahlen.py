#Zufallzahlen
from random import randint
#random.randint()

note = randint(1,9) #schreiben nur randint(1,9)
print(note, end=' -> ')

if note == 1:
    print('Sehr gut')
elif note == 2:
    print('gut')
elif note == 3:
    print('Befriedent')
elif note == 4:
    print('Ausreichend')
elif note == 5:
    print('Mangelhaft')
elif note == 6:
    print('Ungenügend')
else:
    print('Die Note gibt es nicht!')