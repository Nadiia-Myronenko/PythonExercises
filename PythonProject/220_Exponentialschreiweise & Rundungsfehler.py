# Exponentialschreiweise & Rundungsfehler

# Exponentialschreiweise
# mit e oder E
# Eine 2 mit 6 Nullen:
print(2e6)             #2000000.0
print(2 * 10.0 ** 6)   #2000000.0

# Negativer Exponent
# Das Komma 6 Stellen nach links schieben.

print(321e-6) #0.000321

print(0.0000321) #3.21e-05
print(3.21 / 10.0 ** 5) #3.21e-05

#Rundungsfehler bei Floats
# Ein allgemeines Computer - Thema

print(1.1 + 2.2) #3.3000000000000003

print(0.1 * 3 - 0.3) #5.551115123125783e-17
#0.00000000000000005551115123125783 <- fast 0