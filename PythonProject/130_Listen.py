# Listen
# Ein neuer Datentyp.
# Kann mehrere Werte beinhalten
# Entspricht in anderen Sprachen meist dem nummerischen Array.

liste1 = [1, 3, 5, 7]
print(type(liste1))
print(liste1) # [1, 3, 5, 7]

# Indexing
print(liste1[0]) #1
print(liste1[3]) #7

# Slicing
# Funktioniert genau wie bei Strings.
# Liefert eine neue Liste zurück

liste1 = [1, 3, 5, 7]
print(liste1[1:3]) #[3, 5]
print(liste1[:]) # ganze Kopie erstellen

# Listen können Werte von unterschiedlichen Datentypen beiinhalten
liste2 = [1, 2.2, 'Hello', True, [1, 2, 3]]

print(type(liste2[0]))
print(type(liste2[1]))
print(type(liste2[2]))
print(type(liste2[3]))
print(type(liste2[4]))
'''
<class 'int'>
<class 'float'>
<class 'str'>
<class 'bool'>
<class 'list'>
'''

# Bestehende Werte ändern:
liste3 = [1, 3, 5, 7]
liste3[0] = 11
print(liste3) #[11, 3, 5, 7]

# Werte hinzufügen
# Per append() - Methode eine Wert am Ende hinzufügen
liste4 = [1, 3, 5, 7]
print(liste4)
liste4.append(9)
print(liste4) # [1, 3, 5, 7, 9]

# Funktion vs. Methode
# Eine Funktion steht frei wie z.B. print()
# Eine Methode ist immer per Punkt an ein Objekt angehängt
# und ist eine Funktionalität, die sich direkt auf genau dieses Objekt bezieht.

# pop()
liste5 = [1, 3, 5, 7]
zahl1=liste5.pop()
print(zahl1) #7
print(liste5) #[1, 3, 5]


#list() - Funktion
str1 = 'Hello'
liste6 = list(str1)
print(liste6) # ['H', 'e', 'l', 'l', 'o']

# insert()
liste9 = [1, 3, 5, 7]
liste9.insert(0,23)
print(liste9) #[23, 1, 3, 5, 7]
liste9.insert(2,42)
print(liste9) #[23, 1, 42, 3, 5, 7]