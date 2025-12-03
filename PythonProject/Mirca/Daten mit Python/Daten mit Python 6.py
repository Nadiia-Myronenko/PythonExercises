import xml.etree.ElementTree as ET

# XML-Datei einlesen
baum = ET.parse('Mitarbeiterliste.xml')
wurzel = baum.getroot()

# Neuen Mitarbeiter anlegen
neuer_mitarbeiter = ET.Element('Mitarbeiter')

vorname = ET.SubElement(neuer_mitarbeiter, 'Vorname')
vorname.text = 'Mania'

nachname = ET.SubElement(neuer_mitarbeiter, 'Nachname')
nachname.text = 'Neuzugang'

abteilung = ET.SubElement(neuer_mitarbeiter, 'Abteilung')
abteilung.text = 'Datenanalyse'

geburtsdatum = ET.SubElement(neuer_mitarbeiter, 'Geburtsdatum')
geburtsdatum.text = '1986-09-19'

email = ET.SubElement(neuer_mitarbeiter, 'Email')
email.text = 'mania@example.com'


# Neuen Mitarbeiter zur Wurzel hinzufügen
wurzel.append(neuer_mitarbeiter)

# Änderungen zurück in die XML-Datei schreiben
baum.write('Mitarbeiterliste.xml', encoding='utf-8', xml_declaration=True)

print('Neuer Mitarbeiter wurde hinzugefügt!')