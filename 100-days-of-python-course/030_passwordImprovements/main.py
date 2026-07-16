from tkinter import *
from tkinter import messagebox
import json, random
import urllib.request

import pyperclip

FILE_NAME = "data.json"


def get_email():
    try:
        with open("data.json") as f:
            data = json.load(f)
        email = next(iter(data.values()), {}).get("email")
    except FileNotFoundError:
        email = None
    return email

# ---------------------------- PASSWORD GENERATOR ------------------------------- #
word_url = "https://raw.githubusercontent.com/dwyl/english-words/master/words_alpha.txt"
with urllib.request.urlopen(word_url) as f:
    all_words = f.read().decode().split()

words = random.sample(all_words, 1000)
number_chars = [str(i) for i in range(10)]  # ['0', '1', ..., '9']
symbols = ['!', '@', '#', '$', '%', '^', '&', '*', '(', ')', 
           '-', '_', '+', '=', '.', ',', '?', '/', '~']

def generate_password():
    password = ""
    for _ in range(3):
        password += random.choice(words).title()
    for _ in range(2):
        password += random.choice(number_chars)
    password += random.choice(symbols)

    password_entry.insert(0,password)
    pyperclip.copy(password)



# ---------------------------- SAVE PASSWORD ------------------------------- #
def save_password():
    website = website_entry.get()
    email = email_entry.get()
    password = password_entry.get()


    if len(website) == 0 or len(password) == 0:
        messagebox.showerror(title="Error", message="Please make sure you haven't left any fields empty.")
        return


    new_data = {
        website: {
            "email": email,
            "password": password
        }
    }

    if messagebox.askokcancel(title=website, message=f"These are the details entered: \nEmail: {email} \nPassword: {password} \nIs it ok to save?"):
        # Load existing data if file exists
        try:
            with open(FILE_NAME) as f:
                data = json.load(f)
        except FileNotFoundError:
            data = {}
        

        # Merge and save
        data.update(new_data)
        with open(FILE_NAME, "w") as f:
            json.dump(data, f, indent=4)

        website_entry.delete(0, END)
        email_entry.delete(0, END)
        password_entry.delete(0, END)

        email = get_email() or ""
        email_entry.insert(0, email)

def search_password():
    website = website_entry.get()

    try:
        with open("data.json") as f:
            data = json.load(f)
    except FileNotFoundError:
        print("data.json not found")
        return
    
    try:
        website_data = data[website]
    except:
        messagebox.showerror(title="Error", message=f"Website {website} not found")
        return


    messagebox.showinfo(title=f"{website} Password", message=f"User: {website_data['email']} \n Password: {website_data['password']}")
    


    




# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=20, pady=20)

canvas = Canvas(width=200, height=200, highlightthickness=0)
logo_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(row=0, column=1)

web_label = Label(text="Website:")
web_label.grid(row=1, column=0)

email_label = Label(text="Email/Username: ")
email_label.grid(row=2, column=0)

password_label = Label(text="Password: ")
password_label.grid(row=3, column=0)

website_entry = Entry(width=18)
website_entry.grid(row=1, column=1)
website_entry.focus()  # Set focus to the website entry field

email = get_email() or ""

email_entry = Entry(width=35)
email_entry.grid(row=2, column=1, columnspan=2)
email_entry.insert(0, email) 

password_entry = Entry(width=18)
password_entry.grid(row=3, column=1)

search_btn = Button(text="Search", command=search_password)
search_btn.grid(row=1, column=2)

generate_btn = Button(text="Generate Password", command=generate_password)
generate_btn.grid(row=3, column=2)

add_btn = Button(text="Add", width=35, command=save_password)
add_btn.grid(row=4, column=1, columnspan=2)



window.mainloop()
