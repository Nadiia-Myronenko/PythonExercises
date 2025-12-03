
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

# Muss am Ende stehen:
window.mainloop()