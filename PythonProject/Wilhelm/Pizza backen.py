def pizza_backen():
    print('Ofen auf 220C vorheizen...')
    vorgeheizt = True #wir nehmen an, der Ofen ist korrekt vorgeheizt

    if vorgeheizt:
        print('Pizza aus der Verpackung nehmen')
        print('Pizza in den Ofen legen')
        print('Pizza backen')

        kaese_geschmolzen = True
        rand_goldbraun = True

        if kaese_geschmolzen and rand_goldbraun:
            print('Pizza ist fertig!')
        else:
            print('Pizza ist noch nicht fertig - Weiter 2 Minuten backen')
            print('Jetzt ist die Pizza fertig')

        print('Pizza herausnehmen.')
        print('Pizza abkühlen lassen.')
        print('Pizza servieren')

    else:
        print('Ofen ist noch nicht vorgeheizt - bitte warten,')

pizza_backen()