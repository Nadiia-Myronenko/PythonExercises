
# Sternenmuster

# Schreibe ein Python-Programm,
# das folgende Sternchen-Muster auf den Bildschirm schreibt:

"""
* * * *
* * * *
* * * *

*
* *
* * *
* * * *
* * * * *

      *
    * * *
  * * * * *
* * * * * * *
"""

# LÖSUNG


# Quadrat
a=3
b=4
for j in range(a):
    for i in range(b):
        stern = '*'
        print(stern, end = ' ')
    print()
print()

# Gerades Dreieck
c=5
for i in range(1, c+1):
    stern = '* ' * i
    print(stern)
print()

# Gleichschenkliges Dreieck
n=4
for i in range(1, n+1):
    leer= ' ' * 2 * (n-i)
    stern = '* ' * (2*i-1)
    print(leer + stern)
print()