# Debugger
# Zuers einen Breakpoint setzen, indem man auf eine Zeilennummer klickt.
#Rechtsklick und Debug 'dateiname'
# Unten erscheint der Tab 'Debugger'
#Dort immer den Button 'Step into my code' klicken,
# um Zeilenweise durch den Quellcode zu gehen.
x=1
y=2
z=3

x= z+y

for i in range(7):
    x+=1
    y=z+3
    z=x*9
print(x,y,z) #12 102 108