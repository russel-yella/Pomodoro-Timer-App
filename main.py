from tkinter import *
import math
import winsound
from plyer import notification

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
reps = 0
timer = None



# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    if timer:
        window.after_cancel(timer)
        canvas.itemconfig(timer_text, text="00:00")
        title_label.config(text="Timer", font=(FONT_NAME,35,"bold"),fg=GREEN)
        check_mark_label.config(text="")
        start_button.config(state="normal")
        global reps
        reps = 0

# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps
    reps += 1
    start_button.config(state="disabled")

    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60


    if reps % 8 == 0:
        winsound.Beep(1000, 500)
        count_down(long_break_sec)
        title_label.config(text="Break", font=(FONT_NAME,35,"bold"),fg=RED)
        notification.notify(title="Pomodoro Timer",message="Take a 20 min  break.",timeout=5)


    elif reps % 2 == 0:
        winsound.Beep(1000, 500)
        count_down(short_break_sec)
        title_label.config(text="Break", font=(FONT_NAME, 35, "bold"), fg=PINK)
        notification.notify(title="Pomodoro Timer",message=" Take a 5 min  break.",timeout=5)

    else:
        count_down(work_sec)
        title_label.config(text="Work", font=(FONT_NAME, 35, "bold"), fg=GREEN)
        notification.notify(title="Pomodoro Timer",message="Start Working",timeout=5)


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):

    count_mins = math.floor(count / 60)
    count_sec = count % 60
    if count_sec < 10:
        count_sec =f"0{count_sec}"

    canvas.itemconfig(timer_text, text=f"{count_mins:02}:{count_sec}")
    if count > 0:
        global timer
        timer = window.after(1000,count_down,count-1)
    else:
        start_timer()
        marks = ""
        work_sessions = math.floor(reps/2)
        for _ in range(work_sessions):
            marks += "✔"
        check_mark_label.config(text=marks)





# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.configure(padx=100, pady=50, bg=YELLOW)


canvas = Canvas(window, width=200, height=224 , bg=YELLOW, highlightthickness=0)
photo = PhotoImage(file="tomato.png")
canvas.create_image(100, 112, image=photo)
timer_text = canvas.create_text(100,130,text="00:00", fill="white", font=(FONT_NAME,35,"bold"))
canvas.grid(row=1, column=1)

title_label = Label(window, text="Timer", font=(FONT_NAME,35,"bold"),fg=GREEN,bg=YELLOW)
title_label.grid(row=0, column=1)

check_mark_label = Label(window,  font=(FONT_NAME,15,"bold"),fg=GREEN,bg=YELLOW)
check_mark_label.grid(row=4, column=1)

start_button = Button(text="Start", highlightthickness=0, command=start_timer)
start_button.grid(row=2, column=0)

reset_button = Button(text="Reset",highlightthickness=0, command=reset_timer)
reset_button.grid(row=2, column=2)

window.mainloop()