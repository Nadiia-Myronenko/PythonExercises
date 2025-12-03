
class Hund:
    def __init__(self, name, alter):
        self.name = name
        self.alter = alter

hunde = [Hund('Indefix', 3), Hund('Benno', 6), Hund('Dean', 5)]

for hund in hunde:
    print(hund.name, 'ist', hund.alter, 'Jahre alt.')

