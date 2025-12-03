#  Urlaubsanspruch
#
#  Für die Bestimmung des Urlaubsanspruchs der Beschäftigten einer Firma
#  soll ein Programm entwickelt werden.
#  Die Grundlage für die Berechnung des Urlaubsanspruchs
#  bildet die Betriebsvereinbarung.
#  Das Programm soll die Anzahl der Urlaubstage für
#  jeweils einen Beschäftigten berechnen.
#
#  Betriebsvereinbarung:
#  Allen Beschäftigten stehen 26 Tage Urlaub zu.
#  Minderjährige Beschäftigte erhalten 30 Tage Urlaub.
#  Beschäftigte, die älter als 55 Jahre sind, erhalten 28 Tage Urlaub.
#  Beschäftigte mit einer Behinderung ab 50 % erhalten
#  zusätzlich 5 weitere Tage Urlaub.
#  Beschäftigte mit einer Betriebszugehörigkeit von mehr als 10 Jahren
#  erhalten 2 zusätzliche Tage Urlaub.
'''
urlaubstage = 26
alter = 45 # 17, 57
behinderung = 20 # 70
jahre_im_betrieb = 5 #12

print(urlaubstage)


#Zufallzahlen
from random import randint
#random.randint()

note = randint(1,9) #schreiben nur randint(1,9)
print(note, end=' -> ')

'''
urlaubstage = 26
import random
alter = random.randint(13,100)
print('Alter ist ' + str(alter) + ' Jahre alt.')
behinderung_list = [0, 20, 70]
behinderung = random.choice(behinderung_list) # %
print('Behinderung ist ' + str(behinderung) + ' %.')
jahre_im_betrieb = random.randint(0, alter-10)
print('Betriebszugehörigkeit - ' + str(jahre_im_betrieb) + ' Jahren.')

# überprüft Alter
if alter < 18:
    urlaubstage = 30
elif alter > 55:
    urlaubstage = 28

# überprüft Behinderung
if behinderung >= 50:
    urlaubstage += 5

# überprüft Jahre im Betrieb
if jahre_im_betrieb > 10:
    urlaubstage += 2

print('-' * 50)
print('Ergebnis: Sie haben ' + str(urlaubstage) + ' Urlaubstage.')