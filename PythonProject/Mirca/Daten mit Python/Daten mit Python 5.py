import xml.etree.ElementTree as ET

baum = ET.parse('Mitarbeiterliste.xml')
wurzel = baum.getroot()

for mitarbeiter in wurzel.findall('Mitarbeiter'):
    print('Vorname:', mitarbeiter.find('Vorname').text,
          ', Nachname:', mitarbeiter.find('Nachname').text)
