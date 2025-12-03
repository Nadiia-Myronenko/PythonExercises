#Zählschleife

# range() - Funktion
print(list(range(0, 10))) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

#Gibt ein Objekt der Klasse range zurück:
print(range(0, 10))       # range(0, 10)
print(type(range(0,10)))  # <class 'range'>

print(list(range(4, 10))) # [4, 5, 6, 7, 8, 9]

# Schrittweite
print(list(range(4, 10, 2))) # [4, 6, 8] [Anfang, Ende, Schritt]

# Negative Schrittweite
print(list(range(10, 4, -2))) # [10, 8, 6]

# Nur ein Argument
# Dann geht es von vorne bis zu diesem Wert (exklusive)
print(list(range(10))) # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

# for ... in ...
for zahl1 in range(10):
    print(zahl1, end = ' ') # 0 1 2 3 4 5 6 7 8 9

print()

for zahl1 in range(10):
    print ('Hello', end = ' ') # Hello Hello Hello Hello Hello Hello Hello Hello Hello Hello

print()

for zahl1 in range(1, 10):
    print (zahl1, end = '.')
    print(' Hello')
    print()