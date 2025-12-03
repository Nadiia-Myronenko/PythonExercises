# Tuple

# =Datensatz, Zeile
# Nicht Liste. unveränderbar

# Wird per runden Klammern erzeugt:
tuple1 = (1, 2, 3) #(1, 2, 3)
print(tuple1)
print(type(tuple1)) #<class 'tuple'>

tuple2 = (1, 2.2, 'Hello', True, [1, 2], (3, 4))
print(tuple2) #(1, 2.2, 'Hello', True, [1, 2], (3, 4))

#
print(tuple2[4])   #[1, 2]
print(tuple2[1:4]) #(2.2, 'Hello', True)

# tuple()- Methode
print(tuple(range(7))) #(0, 1, 2, 3, 4, 5, 6)

#Zu zusammengehörige Daten, die nicht verändert werden sollen
hintergrund_farbe = (215,44,127)
# hintergrund_farbe[0]=33 # TypeErrorr: 'tuple' ojekt doesn't support item assignment

#Die runde Klammern für das Erzeugen eines Tuples sind oft optimal:
tuple3 = 3, 4
print(tuple3) # (3, 4)