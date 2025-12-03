# Typenkonvertierung
# Type Casting

# str()
# Zum Umwandeln in Strings
zahl1 = 23
zahl1_str = str(zahl1)
print(type(zahl1)) # <class 'int'>
print(type(zahl1_str)) # <class 'str'>

print(zahl1_str + '. Hello') # 23. Hello
print(str(zahl1) + '. Hello') # 23. Hello

# int()
# Zum Umwandeln in einen Integer
print(int('123')) #123
print(type(int('123'))) #<class 'int'>
# eingabe = int(input('Bitte eine Ganzzahl eingeben!'))

# Fließkommazahl zur Ganzzahl machen
print(int(True), int(False)) # 1 0

# float()
print(float(123)) #123.0
print(float('123.45'))

# bool()
print(bool(123)) #True
print(bool(0)) #False
print(bool('Hello')) #True
print(bool('')) #False