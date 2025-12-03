
# Passwort-Qualität

# Schreibe eine Funktion, die die Qualität von Passwörtern nach
# einem einfachen Punktesystem bewertet.
# Es gelten dabei die folgenden
# Regeln:
# – Passwort mit 7 oder weniger Zeichen: immer 0 Punkte,
# - egal, welche Kriterien noch erfüllt sind.
# – Ab 8 Zeichen: 1 Punkt
# – Enthält sowohl Groß- als auch Kleinbuchstaben: +1 Punkt
# – Enthält mehr als sechs unterschiedliche Zeichen: +1 Punkt !!!!!!!!!!
# – Enthält zumindest eine Ziffer: +1 Punkt
# – Enthält zumindest ein Sonderzeichen: +1 Punkt
# Beispiele:
# – 'abc': 0 Punkte
# – 'abcdefghij': 2 Punkte
# – 'ab1122$$!!': 3 Punkte
# – 'Abcd1234$!': 5 Punkte

def passw_qualit(password):

    # Überpüfung, ob das Passwort aus mehr als 7 Buchstaben besteht
    zeichen_zahl = len(password)
    print('Ihr Password',password, 'besteht aus', zeichen_zahl, 'Zeichen.')

    if zeichen_zahl > 7:
        print('Es enthält:')
        punkte = 1
        # Zahl von Kleinbuchstaben berechnen
        kleinbuchstaben_zahl=0
        for i in range(0,zeichen_zahl):
            if password[i].islower():
                kleinbuchstaben_zahl += 1
        print(kleinbuchstaben_zahl, 'Kleinbuchstaben.')

        # Zahl von Großbuchstaben berechnen
        grossbuchstaben_zahl = 0
        for i in range(0, zeichen_zahl):
            if password[i].isupper():
                grossbuchstaben_zahl += 1
        print(grossbuchstaben_zahl, 'Grossbuchstaben.')

        # Überprüfung, ob ee sowohl Kleinbuchstaben als auch Großbuchstaben gibt
        if kleinbuchstaben_zahl > 0 and grossbuchstaben_zahl > 0:
            punkte += 1

        # Überprüfung, ob es Ziffern gibt
        # Zahl von Ziffern berechnen
        ziffern_zahl = 0
        for i in range(0,zeichen_zahl):
            if password[i].isdigit():
                ziffern_zahl += 1
        if ziffern_zahl > 0:
            punkte += 1
        print(ziffern_zahl, 'Ziffern.')

        # Überprüfung, ob das Passwort zumindest ein Sonderzeichen enthält
        sonderzeichen_zahl = zeichen_zahl - (kleinbuchstaben_zahl + grossbuchstaben_zahl + ziffern_zahl)
        if sonderzeichen_zahl > 0:
            punkte += 1
        print(sonderzeichen_zahl, 'Sonderzeichen')




        # Überprüfung, ob das Password mehr als sechs unterschiedliche Zeichen enthält

        unterschiedliche_zeichen = []

        for zeichen in password:
            print('zeichen', zeichen)
            if zeichen not in unterschiedliche_zeichen:
                unterschiedliche_zeichen.append(zeichen)
        if len(unterschiedliche_zeichen) > 6:
            punkte += 1
            print('Mehr, als 6 unterschiedliche Zeichen')
        else:
            print('In diesem password gibt es nur sechs oder weniger, als 6 unterschiedliche Zeichen')
        # Output von Punkten, die das Passwort bekommt
        print(punkte, 'Punkte')


    else:  # if zeichen_zahl <= 7
        punkte = 0
        print(punkte,'Punkte', ', denn das Password besteht aus weniger als 8 Buchstaben')

passw_qualit('abcdefghijklmnop')