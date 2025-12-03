# pip
# Python Paketmanager
# pip steht für: pip installs packages
# Rekursives Akronym
# GNU - GNU is not Unix

# In der Konsole
# >python -V
# >pip -V

# Ein neues Paket installieren
# > pip install emoji

import emoji
print(emoji.emojize(('Python ist :thumbs_up:'))) # Python ist 👍

#Der Pakete-Index
# https://pypi.org
# Emoji im Internet
# https://pypi.org/project/emoji

# >pip install matplotlib

# gauss() & matplotlib

# random.gauss()
# Normalverteilung, Glockenkurve, Gauss'sche Glocke
from random import gauss

e = 100  # Erwartungswert
st = 50  # Standardabweichung
print(gauss(e, st))

# Konsole: > pip install matplotlib

import matplotlib.pyplot as pyplot

nums = []
for _ in range(10_000):
    nums.append(gauss(e, st))

# print(nums)

pyplot.hist(nums, bins=100)
pyplot.show()