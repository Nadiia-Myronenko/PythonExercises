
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


# Muss am Ende stehen:
window.mainloop()