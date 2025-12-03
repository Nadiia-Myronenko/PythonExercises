# while

#while als Zählschleife
for i in range(5):
    print(i, end= ' ') # 0 1 2 3 4
print()

i = 0
while i < 5:
    print(i, end=' ') # 0 1 2 3 4
    i += 1            # i = i + 1
print()

# Stärke von while: die Anzahl der Durchläufe ist nicht bekannt
# Das while  wird mit SOLANGE übersetzt
i = 1
while i < 10000:
    print(i, end=' ')  # 1 2 6 42 1806
    i += i * i         # i = i + i * i
print()

# Endlos-Schleife
'''
i = 0
while i < 10:
    print(i, end=' ')
'''