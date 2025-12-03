# String
# Zeichenkette
vorname = 'Peter'
nachname = 'Wellert'
print(type(vorname)) #<class 'str'>

# String-Verkettung
# Konkatenation, concatenation.
# Fügt zwei Strings zu einem String zusammen
print (vorname + nachname)  #PeterWellert
print(vorname + ' ' + nachname) #Peter Wellert

# String-Multiplikation

print('Hallo' * 7) #HalloHalloHalloHalloHalloHalloHallo
# Falsch:
# print('Hallo' * 7.0) #TypeError: can't multiply sequence by non-int of type 'float'
print(7 * 'Hallo') #HalloHalloHalloHalloHalloHalloHallo
