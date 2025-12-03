# Die GUI tkinter
import tkinter
from tkinter import *
import sys

window = Tk()
print(type(window))
window.title('Dein Assistent bei der Suche nach Liebe')
window.geometry('1000x384')

#Label

label_alter = Label(window, text = 'Machen Sie den Test, um herauszufinden, wie Sie Ihre Liebe finden können.', font = ('Arial', 10))
#label_alter.pack(expand=True, fill=BOTH) #zentrieren
label_alter.grid(column=0, row=1, padx=300, pady=10, sticky ='w')

button = Button(window, text= 'Test starten', font=('Arial', 12))
button.grid(column=0, row=3, pady=10)


window.mainloop()