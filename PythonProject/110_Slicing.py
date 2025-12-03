# Slicing & Indexing

# Indexing.
# In eckigen Klammern hinter dem String den Index angeben
# und dann wird nur das entschprechende Zeichen angesprochen.
#Strings sind null-Basiert: die Zählweise geht bei 0 los

str1 = 'Hello World'
print(str1[0]) # H
print(str1[6]) # W

# Slicing per Teilbereichsoperator (:)
# str[Anfang:Ende]
# Anhang ist inklusive und Ende ist exclusive!!!
str2 = 'Hello World'
print(str2)
print(str2[1:3]) #el
print(str2[0:4]) #Hell
# 0 als Anfang ist Standard und kann weggelassen werden:
print(str2[:4])  #Hell
# Wird Ende weggelassen, wird bis zum Ende geschnitten:
print(str2[6:]) # World

# Negative Indexe
#
str3 = 'Hello World'
print(str3[-0]) #H ,weil -0=0!!!!
print(str3[-1]) #d
print(str3[-2]) #l
print(str3[-5:-2]) # Wor
print(str3[6:-2]) # Wor

# Schrittweite
#[Anfang:Ende:Schrittweite]

str4 = 'Hello World'
print(str4[1:10:3]) #eoo
print(str4[::2]) #HloWrd

#Negative Schrittweite
str5 = 'Hello World'
print(str5[::-1]) #dlroW olleH
print(str5[10:2:-2]) #drWo
