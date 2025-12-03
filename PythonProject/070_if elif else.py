#if elif else

#Kontrollstruktur
#Verzweigung

#if
#Wenn die Bedingung True ist, führe den eingerückten Quellcode aus.
zahl1 = 23
#zahl1=24
if zahl1==23:
     print('Super, zahl1 ist 23!')

# if else
     wetter1 = 'Bewölkt'
     if wetter1 == 'Regen':
          print('Mist, es regnet!')
     else:
          print('Super, kein Regen!')

# if elif (mit noch einer Bedingung)
# Wenn die if-Bedingung true ist, führe den if-Block aus.
# Sonst wenn die elif Bedingung True ist, führe den elif-Block aus.
# Es kann auch nichts ausgeführt werden. z.B.:
wetter2 = 'Bewölkt'
if wetter1 == 'Regen':
     print('Mist, es regnet!')
elif wetter2 =='Sonne':
     print('Toll, die Sonne scheint!')

# Man kann auch so separieren:
zahl3 = 12; zahl4 = 17

# if elif else
wetter3 = 'Sonne'
if wetter3 == 'Regen':
     print('Mist, es regnet!')
elif wetter3 == 'Schnee':
     print('Super, es schneit!')
else:
     print('Kein Niederschlag')  #Kein Niederschlag

# Mehrere elif
# es wird höchstens ein Fall/Block ausgeführt
note = 1

if note == 1:
    print('Sehr gut')
elif note == 2:
    print('gut')
elif note == 3:
    print('Befriedent')
elif note == 4:
    print('Ausreichend')
elif note == 5:
    print('Mangelhaft')
elif note == 6:
    print('Ungenügend')
else:
    print('Die Note gibt es nicht!')