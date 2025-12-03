# Funktionen

#Prozedurale Programmierung
# Weil die Funktionen früher Prozeduren hiessen

# Funktiondefinition
# mit dem schlüsselwort def

def meine_erste_funktion():
    print('Hello World')

# Funktionaufruf
meine_erste_funktion() #Hello World

# Vorteil: Man kann Funktion mehrmals ausführen
meine_erste_funktion() #Hello World
meine_erste_funktion() #Hello World
meine_erste_funktion() #Hello World

# Parameter in den runden Klammern bei der Funktiondefinition
def gib_aus(text):
    print(text)

# Argumente
gib_aus('Hello') #Hello
gib_aus('World') #World

# Mehrere Parameter/Argumente
def gib_mehrfach_aus(text, anzahl):
    #print(text * anzahl)
    for i in range(anzahl):
        print(text, end=' ')
    print()

# text: & anzahl: wird von PyCharm zur Information eingefügt:
gib_mehrfach_aus('Hello ', 3) #Hello  Hello  Hello

# Funktionsbezeichner
# lower_snake_schreibweise
# Sollte eine Handlungsaufforderung (Imperativ) sein oder den Rückgabewert beschreiben.

#return
# Schlüsselwort zur Rückgabe von Werten
def addiere(zahl1, zahl2):
    result = zahl1 + zahl2
    return result
print(addiere(3,4))
print(addiere(23,42)) # 65

rechnung = addiere(11,17)
ausgabe = 'Rechnung ' + str(rechnung)
print(ausgabe) #Rechnung 28

# Default - Parameter
# Definiert einen Standart - Wert, der genommen wird,
# wenn das entsprechende Argument nicht mit Übergeben wird.
# Default Parameter solten am Ende der Liste stehen.

def addiere2(zahl1, zahl2=1):
    return zahl1 + zahl2

print(addiere2(7))  #8
print(addiere2(23,42)) #65

# Es kann beliebig viele Default- Parameter geben
def addierte3(zahl1, zahl2=1, zahl3=1):
    return zahl1 + zahl2 + zahl3

print(addierte3(7)) #9
print(addierte3(7,3)) #11
print(addierte3(7,3,4)) #14