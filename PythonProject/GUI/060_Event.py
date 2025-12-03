
from tkinter import  *
window = Tk()
window.title('Urlaubsanspruch')
window.geometry('512x384')

#Label
label_alter = Label(window, text = 'Alter', font = ('Arial', 24))
label_alter.grid(column=0, row=0)

#Betriebszugehörigkeit bz
label_bz = Label(window, text = 'Betriebszugehörigkeit', font = ('Arial', 24))
label_bz.grid(column=0, row=1)

# Betriebszugehörigkeit bg
label_bg = Label(window, text = 'Betriebsgrad', font = ('Arial', 24))
label_bg.grid(column=0, row=2)

#Button
button = Button(window, text= 'Absenden', font=('Arial', 18))
button.grid(column=1, row=3)

# Entry
# Eingabefelder
entry_alter = Entry(window, width=10, font=('Arial', 20))
entry_alter.grid(column=1, row=0)
entry_bz = Entry(window, width=10, font=('Arial', 20))
entry_bz.grid(column=1, row=1)
entry_bg = Entry(window, width=10, font=('Arial', 20))
entry_bg.grid(column=1, row=2)

# Label für Result
label_res1 = Label(window, text = 'Urlaubstage', font = ('Arial', 24))
label_res1.grid(column=0, row=4)
label_res2 = Label(window, text = 'Ergebnis', font = ('Arial', 24))
label_res2.grid(column=1, row=4)

#Event
# Funktion, die beim Klicken des Buttons ausgeführt werden soll
def clicked():
    #print('Test')
    label_res2.configure(text='It works!')
    alter = entry_alter.get()
    #print(alter)
    print(type(alter)) #<class 'str'>
    alter = int(alter)
    bz = int(entry_bz.get())
    bg = int(entry_bg.get())
    urlaub = 26

    #Algorithmus
    if alter < 18:
        urlaub += 4
    elif alter > 55:
        urlaub += 2

    if bz > 10:
        urlaub += 2
    if bg >= 50:
        urlaub += 5
    label_res2.configure(text=str(urlaub))



#Button
button = Button(window, command=clicked, text= 'Absenden', font=('Arial', 18))
button.grid(column=1, row=3)


# Muss am Ende stehen:
window.mainloop()