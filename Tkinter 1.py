from tkinter import *
window=Tk()
window.title("Tkinter libray")
window.geometry("450x450")

l1=Label(text="Welcome to Tkinter Library", fg="white", bg="black")
l1.pack()

b1=Button(text="Enter")
b1.place(x=100, y=100)

e1=Entry()
e1.pack()

window.mainloop()