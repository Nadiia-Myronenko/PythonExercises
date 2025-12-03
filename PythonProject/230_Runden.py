# Runden

# round()
print(round(4.49)) # 4

#Python rundet mathematisch.
# Bei .5 wird zur geraden Zahl gerundet.
print(round(0.5)) #0
print(round(1.5)) #2
print(round(2.5)) #4
print(round(3.5)) #4
print(round(4.5)) #4

print(round(0.500000001)) #1

# round(zahl[, stellen])
print(round(12.34567,2)) # 12.35

#Oldschool runden:
print(round(12.34567 * 100) / 100)  # 12.35

# math.ceil()
#Deutsch - Decke
# Aufrunden
import math
print(math.ceil(9.1)) #10
print(math.ceil(-7.8)) #-7

# math.floor()
#Deutsch - Boden
# Abrunden.
#Runde richtet Minus-Unendlich
print(math.floor(6.8)) #6
print(math.floor(-4.2)) #-5
