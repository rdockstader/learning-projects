from tkinter import *

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 2
SHORT_BREAK_MIN = 1
LONG_BREAK_MIN = 5
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- # 
def reset_timer():
    global reps
    window.after_cancel(timer)
    reps = 0
    main_label.config(text="Timer", fg=GREEN)
    canvas.itemconfig(timer_text, text="00:00")
    check_marks.config(text="")

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    time_in_min = 0
    if reps == 8:
        time_in_min = LONG_BREAK_MIN
        main_label.config(text="Break", fg=RED)
    elif reps % 2 == 0:
        time_in_min = WORK_MIN
        main_label.config(text="Work", fg=GREEN)
    else:
        time_in_min = SHORT_BREAK_MIN
        main_label.config(text="Break", fg=PINK)

    checks = ""
    for _ in range(reps // 2):
        checks += "✓"
    check_marks.config(text=checks)
    
    reps += 1
    if reps > 8:
        reps = 0

    count_down(time_in_min * 60)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    count_min = count // 60
    count_sec = count % 60
    if count_sec < 10:
        count_sec = f"0{count_sec}"
    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if count > 0:
        global timer
        timer = window.after(1000, count_down, count - 1)
    else:
        start_timer()

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)



main_label = Label(text="Timer", fg=GREEN, bg=YELLOW, font=(FONT_NAME, 50))
main_label.grid(column=1, row=0)

canvas = Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=tomato_img)
timer_text = canvas.create_text(100, 130, text="00:00", fill="white", font=(FONT_NAME, 35, "bold"))
canvas.grid(column=1, row=1)

button_start = Button(text="Start", highlightthickness=0, command=lambda: start_timer())
button_start.grid(column=0, row=2)

button_reset = Button(text="Reset", highlightthickness=0, command=lambda: reset_timer())
button_reset.grid(column=2, row=2)

check_marks = Label(fg=GREEN, bg=YELLOW, text="✓", font=(FONT_NAME, 20))
check_marks.grid(column=1, row=3)


window.mainloop()