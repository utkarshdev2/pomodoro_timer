from tkinter import *
# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 1
SHORT_BREAK_MIN = 1
LONG_BREAK_MIN = 20
reps = 0
checkmark = ""
timer = False
# ---------------------------- TIMER RESET ------------------------------- # 
def timer_reset():
    global reps, checkmark, timer
    reps = 0
    checkmark = ""

    timer_label.config(text="Timer")
    tick.config(text=checkmark)
    canvas.itemconfig(timer_text, text="00:00")
    timer = False


# ---------------------------- TIMER MECHANISM ------------------------------- # 
def start_timer():
    global reps, timer
    reps += 1

    timer = True
    
    #All times in seconds
    work_sec = WORK_MIN * 60
    short_break_sec = SHORT_BREAK_MIN * 60
    long_break_sec = LONG_BREAK_MIN * 60

    
    if reps % 8 == 0:
        count_down(long_break_sec)
        timer_label.config(text="Break!", fg=RED)
    elif reps % 2 == 0:
        count_down(short_break_sec)
        timer_label.config(text="Break!", fg= PINK)
    else:
        count_down(work_sec)
        timer_label.config(text="Work!")


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- # 
def count_down(count):
    count_min = count // 60
    count_sec = count % 60
    global checkmark

    if not timer:
        return

    if count_sec < 10:
        count_sec = "0" + str(count_sec)

    canvas.itemconfig(timer_text, text=f"{count_min}:{count_sec}")
    if count > 0 and timer == True:
        window.after(50, count_down, count-1)
    elif count <= 0 and timer == True:
        start_timer()
        if reps % 2 == 0:
            checkmark += "✔️"
            tick.config(text=checkmark)

# ---------------------------- UI SETUP ------------------------------- #
window = Tk()
window.title("Pomodoro")
window.config(padx=100, pady=50, bg=YELLOW)

tomato_img = PhotoImage(file="tomato.png")
canvas = Canvas(width=210, height= 230, bg=YELLOW, highlightthickness=0)
canvas.create_image(103, 118, image= tomato_img)
timer_text = canvas.create_text(103, 130, text="00:00", fill="white", font=(FONT_NAME, 32, "bold"))
canvas.grid(column=1, row=1)

timer_label = Label(text="Timer", font=(FONT_NAME, 40, "bold"), bg=YELLOW, fg=GREEN)
timer_label.grid(column=1, row=0)

start_button = Button(text="Start", command=start_timer)
start_button.grid(column=0, row=2)

reset_button = Button(text="Reset", command=timer_reset)
reset_button.grid(column=2, row=2)

tick = Label(text=checkmark, bg= YELLOW, fg=GREEN)
tick.grid(column=1, row=3)

window.mainloop()