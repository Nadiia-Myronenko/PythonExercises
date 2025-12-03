# import

# Das ganze Modul importieren
#
import random
print(random.randint(1,6))       #1 bis 6
print(random.random())                 # 0 bis 0,9999999999

# Gezielt eine Funktion importieren
# Eine Funktion beeinhaltet ausführbaren Quellcode, der immer wieder ausgeführt werden kann.

from random import randint
print(randint(1,6))