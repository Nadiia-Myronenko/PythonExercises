#in-Operator

# Englisch: Memberschip - Operator

# Testet, ob ein Wert in einer Sequenz vorhanden ist.
# Evaluiert zu einem Boolean.

zahlen = [1, 4, 7, 9]
print(4 in zahlen) #True
print(5 in zahlen) #False

print(3 in (2, 3, 6)) #True
print('e' in 'Hello') #True
print('a' in 'Hello') #False

# not in
print(4 not in (2, 3, 6)) #True
print(not (4 in (2, 3, 6))) #True

# Als Oder-Ersatz
zahl1 = 7
print(zahl1 ==7 or zahl1 == 8) #True
print(zahl1 in (7, 8))         #True

# Besser skalierbar:
print(zahl1 in (7, 8, 9, 10)) #True