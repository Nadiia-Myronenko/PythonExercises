# List Comprehension

# Comprehension in Deutsch: Verständnis, Fassungsvermögen

# Klassische Schleife

liste1 = []
for i in range(1, 6): # 1 2 3 4 5
    liste1.append(i ** 2)
print(liste1) #[1, 4, 9, 16, 25]

# Per List Comprehension
liste2 = [i ** 2 for i in range(1, 6)]
print(liste2) # [1, 4, 9, 16, 25]