# Eingabe-Ausgabe

# Ausgabe

# print
print(1, 2, 3) #1 2 3

# Separator,
# standard - Leerzeichen
# Erscheint zwischen Übergebenen Argumenten
print(1, 2, 3, sep='-') # 1-2-3

#Ende
# Standard-Ende ist ein Zeilenumbruch: end='\n'
print(1, end= ' ')
print(2)
print(3)

print('Hello\nWord')
#Hello
#Word
print('Hello\n\nWord')

#Eingabe

#input()
#Stopp die Ausführung des Programms und warte auf eine Eingabe in der Konsole.
name = input('Bitte deinen Namen eingeben')
print('Hallo', name)
print(type(name)) #gibt immer <class 'str'> zurück