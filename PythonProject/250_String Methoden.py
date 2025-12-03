# String Methoden

# upper(), lower()
print('abcdefg'.upper()) #ABCDEFG
print('Hello'.lower()) #hello

# Methoden zum Testen
#Geben alle einen Boolean zurück

#islower()
# testet, ob alle Kleinbuchstaben
# Nicht-Buchstaben werden ignoriert.
print('fgfgf'.islower())       #True
print('gdfghgf,..'.islower())  #True
print('gfdgg-ASD'.islower())   #False

# isupper()
# testet, ob alle Großbuchstaben
# Nicht-Buchstaben werden ignoriert.
print('FFFGG'.isupper()) #True
print('FFSF.,.,.,'.isupper()) #True
print('FGGFGF.,.--fggg'.isupper())  #False

# isdigit()
# Ziffern 0-9?
print('12345'.isdigit()) #True
print('123.555'.isdigit()) #Falsch

# https://docs.python.org/3/library/stdtypes.html#string-methods
# https://www.w3schools.com/python/python_ref_string.asp