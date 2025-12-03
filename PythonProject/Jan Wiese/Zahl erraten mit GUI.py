from tkinter import *
from random import randint

zuRateneZahl = randint(1, 100)

def zufallsfarbe():
    rot = str(hex(randint(0, 225)))
    rot=rot.replace('0x', '')
    grün = str(hex(randint(0, 225)))
    grün = grün.replace('0x', '')
    blau = str(hex(randint(0, 225)))
    blau = blau.replace('0x', '')
    farbstring = '#' + rot + grün + blau
    return farbstring

def erraten():
    auswahl = int(eingabefeld.get())
    if auswahl >= 100:
        ausgabelabel.config(text = "Aber die Zahl soll < 100 sein! :))))")
    elif auswahl > zuRateneZahl:
        ausgabelabel.config(text="Die richtige Zahl ist kleiner.")
    elif auswahl < zuRateneZahl:
        ausgabelabel.config(text="Die richtige Zahl ist größer.")
    else:
        ausgabelabel.config(text="Du hast die Zahl erraten!")

    fenster.configure(bg =  zufallsfarbe())
    print(zufallsfarbe())

fenster = Tk()
fenster.title('Zahl erraten')
fenster.wm_geometry('450x200+2650+400')
fenster.configure(bg='lightblue')
eingabelabel1 = Label(fenster, text = 'Rat mal, an welche Zahl < 100 ich gedacht habe :)')
eingabelabel1.grid(row=0, column=0, padx=10, pady=10, sticky ='w')
eingabefeld = Entry(fenster)
eingabefeld.grid(row=0, column=1)
erratenButton = Button(fenster, text = 'Antwort abgeben', command = erraten)
erratenButton.grid(row=1, column = 1, pady=25, sticky = 'w')
ausgabelabel = Label(fenster, text = 'Du hast noch nichts angegeben.')
ausgabelabel.grid(row=2, column=0, padx = 10)

fenster.mainloop()




