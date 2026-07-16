from tkinter import *

def action():
    user_input = entry.get()

    miles = int(user_input)
    km = miles * 1.60934
    output_label.config(text=f"{km:.2f}")

window = Tk()
window.title("Miles to KM converter")
window.minsize(width=100, height=50)
window.config(padx=10,pady=10)

entry = Entry(width=5)
#Add some text to begin with
entry.insert(END, string="20")
entry.grid(row=1, column=1)

miles_label = Label(text="Miles")
miles_label.grid(row=1, column=2)

equal_to_label = Label(text="Is Equal To ")
equal_to_label.grid(row=2, column=0)

output_label = Label()
output_label.grid(row=2, column=1)

km_label = Label(text="km")
km_label.grid(row=2, column=2)

button = Button(text="Calculate", command=action)
button.grid(row=3, column=1)


window.mainloop()