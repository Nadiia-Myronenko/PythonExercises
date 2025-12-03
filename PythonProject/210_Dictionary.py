# Dictionary

# Deutsch - Wörterbuch

# Zum erzeugen geschweifte Klammern mit einem Doppelpunkt zwischen Schlüssel (key) und Wert (value)


dict1 = {'Stadt': 'City'}
print(dict1)         #{'Stadt': 'City'}
print(type(dict1))   # <class 'dict'>

dict2 = {'vorname': 'Peter', 'nachname': 'Wellert', 'alter': 39}
print(dict2) #{'vorname': 'Peter', 'nachname': 'Wellert', 'alter': 39}

# Einzelne Schlüssel per eckigen Klammern auslesen
print(dict2['nachname']) #Wellert

# Neubelegung eines bestehenden Wertes
# Dictionarys sind veränderbar (mutable)
dict2['vorname'] = 'Paul'
print(dict2) #{'vorname': 'Paul', 'nachname': 'Wellert', 'alter': 39}

# Ein neues Schlüssel-Wert-Paar hinzufügen:
dict2['email'] = 'wellert@web.de'
print(dict2) #{'vorname': 'Paul', 'nachname': 'Wellert', 'alter': 39, 'email': 'wellert@web.de'}


# Integer funktionieren auch als Keys:
dict3 = {1: 'Peter', 2: 'Paul', 3: 'Mary'}

# clear()
# löscht den Inhalt
dict3.clear()
print(dict3) #{}