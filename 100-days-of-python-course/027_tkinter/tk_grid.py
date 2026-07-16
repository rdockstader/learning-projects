from tkinter import *

def action():
    print("Do something")

window = Tk()
window.title("Widget Examples")
window.minsize(width=500, height=500)

label = Label(text="Label")
label.grid(row=0, column=0)

button = Button(text="Click Me", command=action)
button.grid(row=1, column=1)

button = Button(text="New Button", command=action)
button.grid(row=0, column=2)
            
entry = Entry(width=30)
#Add some text to begin with
entry.insert(END, string="Some text to begin with.")

entry.grid(row=2, column=3)


window.mainloop()