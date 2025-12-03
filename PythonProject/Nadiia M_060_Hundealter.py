# Hundealter

# Hundeliebhaber stellen sich häufig die Frage,
# wie alt ihr Hund wohl wäre, wenn er kein Hund, sondern ein Mensch wäre.
# Landläufig rechnet man Hundejahre in Menschenjahre um,
# indem man das Alter des Hundes mit 7 multipliziert.
# Je nach Hundegröße und Rasse sieht die Umrechnung jedoch etwas komplizierter aus,
# z.B.:
# - Ein einjähriger Hund entspricht in etwa einem 14-jährigen Menschen.
# - 2 Jahre eines Hundes entsprechen 22 Jahre eines Menschen.
# - Ab dann entspricht ein Hundejahr jeweils 5 Menschenjahren.

# Schreibe ein Programm, das das Alter eines Hundes erfragt und dann nach obiger
# Methode berechnet, welchem Alter in Menschenjahren das entspricht.

hund_alter = str(input('Wie alt ist Ihr Hund?\n'))
print('Der Hund hast ein Alter', hund_alter, 'Jahre alt.')
hund_alter = int(hund_alter)
if hund_alter == 1:
    mensch_alter = 14
elif hund_alter == 2:
    mensch_alter = 22
elif hund_alter >=3:
    mensch_alter = 22 + (hund_alter - 2) * 5
else:
    print('Etwas ist schief gegangen.')
print('Wenn er kein Hund, sondern ein Mensch wäre, wäre Ihr Hund', mensch_alter, 'Jahre alt.')