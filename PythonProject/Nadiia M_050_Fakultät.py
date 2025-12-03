# Fakultät

"""
Schreibe ein Skript, dass ermittelt,
welche Zahl möglichst groß ist,
ohne dass ihre Fakultät über 1.000.000.000 ist.

Hinweis:
Fakultät von 5 (Kurzschreibweise: 5!):
1 * 2 * 3 * 4 * 5 = 120
"""

i = 1
fak = 1

while fak <= 1_000_000_000:
    i += 1
    fak *= i
print(i-1, 'ist die möglichst größte Zahl, ohne dass ihre Fakultät über 1.000.000.000 ist.')
print('-'*50)

# Vom Lehrer (wie ein Fakultät finden):

print('Vom Lehrer:')
zahl=1
faku=1

while True:
    faku=faku * zahl
    if faku >6:
        break
    print(zahl, faku)
    zahl=zahl+1



