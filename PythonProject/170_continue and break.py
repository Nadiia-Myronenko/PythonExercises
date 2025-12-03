# continue and break

#continue
#Beendet den aktuellen Schleifendurchlauf vorzeitig
# Macht nur im if Sinn
for i in range(1, 10):
    if i == 7:
        continue
    print(i, end=' ') #1 2 3 4 5 6 8 9
print()

#Alternative ohne continue:
for i in range(1, 10):
    if i != 7:
        print(i, end=' ') #1 2 3 4 5 6 8 9
print()

# Exkurs: Mit  range()
for i in range(1, 10):
    # if i in (7,8)
    if i in range(7, 8+1):
        continue
    print(i, end=' ') #1 2 3 4 5 6 9
print()

#break
# beendet die Schleif komplett
# Macht nur im if Sinn
for i in range(1, 10):
    if i == 7:
        break
    print(i, end =' ') #1 2 3 4 5 6
print()

#
from random import randint
c=0
while True:
    c = c + 1
    if randint(1,6) == 6:
        print(c)
        break