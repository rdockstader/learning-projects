import tkinter as tk
import pandas as pd
import random

BACKGROUND_COLOR = "#B1DDC6"


# load data
data_file = pd.read_csv("data/french_words.csv")
french_words = data_file.set_index("French")["English"].to_dict()

def get_next_word(should_delete=False):
    global cur_word
    if should_delete:
        french_words.pop(cur_word)

    cur_word = random.choice(list(french_words.keys()))
    canvas.itemconfig(language_label, text="French")
    canvas.itemconfig(word_label, text=cur_word)
    canvas.itemconfig(canvas_image, image=front_image)
    start_timer()

def flip_card():
    canvas.itemconfig(language_label, text="English")
    canvas.itemconfig(word_label, text=french_words[cur_word])
    canvas.itemconfig(canvas_image, image=back_image)

timer = None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    window.after_cancel(timer)

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    count_down(3)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)
    else:
        flip_card()



# main UI
window = tk.Tk()
window.title("Flashy")
window.config(padx=50, pady=50, background=BACKGROUND_COLOR)

# images

back_image = tk.PhotoImage(file="images/card_back.png")
front_image = tk.PhotoImage(file="images/card_front.png")

right_image = tk.PhotoImage(file="images/right.png")
wrong_image = tk.PhotoImage(file="images/wrong.png")

#sub-canvas
canvas = tk.Canvas(window, width=800, height=526, background=BACKGROUND_COLOR, highlightthickness=0)
#image
canvas_image = canvas.create_image(380, 526/2, image=front_image)
#labels

cur_word = random.choice(list(french_words.keys()))
language_label = canvas.create_text(400, 150, text="French", font=("Arial", 40, "italic"))
word_label = canvas.create_text(400, 263, text=cur_word, font=("Arial", 60, "bold"))

canvas.grid(row=0, column=0, columnspan=2)

#buttons

right_button = tk.Button(image=right_image, relief="flat", bd=0, highlightthickness=0, command=lambda: get_next_word(should_delete=True))
right_button.grid(row=1, column=1)

wrong_button = tk.Button(image=wrong_image, relief="flat", bd=0, highlightthickness=0, command=get_next_word)
wrong_button.grid(row=1, column=0)


start_timer()

window.mainloop()