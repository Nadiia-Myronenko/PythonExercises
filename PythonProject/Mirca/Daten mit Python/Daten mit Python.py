import csv
file_name ='MitarbeiterListe.csv'

# Aufgabe 1
with open(file_name, 'r', newline = '') as csvfile:
    reader =csv.reader(csvfile)
    for row in reader:
        print(row)

