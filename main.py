#Import nessary libraries
from tkinter import *
from datetime import date

#Create  window
root = Tk()
root.title("Getting started with Widgets")
root.geometry("400x300")

#Add Widgets
#Add a label
lbl = Label(text="Hey There!" , fg="white" , bg="#F5B9E8", height=1, width=300)

name_lbl = Label(text="Full name", bg ="3895D3")
name_entry = Entry()

def display():
    name = name_entry.get()
    global Message
    Message ="Welcome to Application! \nToday's date is:" \
    greet = "Hello " + name+ "\n"
    text_box.insert(END,greet)
    text_box.insert(END,Message)
    text_box.insert(END,date.today())
btn = Button(text="Begin", command=display, height=1, bg="#1261A0", fg="white")

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pacl()


root.mainloop()
