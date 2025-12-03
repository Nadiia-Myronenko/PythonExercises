class Hund:
    
    def __init__(self, nameDesHundes, alterDesHundes): #Konstruktor: heißt in Python immer __init__
                                                       #er schreibt übergebenen Werte in die Attribute
        self.name = nameDesHundes
        self.alter = alterDesHundes

    def bellen(selfself):
        print("Wuff!")

hundVonObelix = Hund("Indefix", 3)
# Das werden die Eigenschaften des Objekts hund übergeben
# (Der Parameter self des Konstruktors (__init__) bekommt automatisch das neue Objekt (HundVonObelix))
print(hundVonObelix.name)
print(hundVonObelix.alter)
hundVonObelix.bellen()

hundVonJan = Hund("Stoppel", 5)
print(hundVonJan.name)
print(hundVonJan.alter)