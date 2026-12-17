
from tkinter import Tk,Label,Entry,Button, END
import random
from tkinter.ttk import Combobox
window = Tk()
window.title("ttbootstrap")
num1_entry = Entry(window, width=15)
num1_entry.grid(row=2, column=0, pady=10, padx=10)
num2_entry = Entry(window, width=15)
num2_entry.grid(row=2, column=1, pady=10, padx=10)
num3_entry = Entry(window, width=15)
num3_entry.grid(row=2, column=2, pady=10, padx=10)
num4_entry = Entry(window, width=15)
num4_entry.grid(row=2, column=3, padx=10, pady=10)
num5_entry = Entry(window, width=15)
num5_entry.grid(row=2, column=4, padx=10, pady=10)
num1 = 0
num2 = 0
num3 = 0
num4 = 0
num5 = 0
timer_seconds = 60
timer_id = None
attempts = 3
def countdown():
    global timer_seconds, timer_id

    timer_label.config(text=f"Time: {timer_seconds}")

    if timer_seconds > 0:
        timer_seconds -= 1
        timer_id = window.after(1000, countdown)

    else:
        timer_id = None
        message_label.config(text="Game Over! Time's up.")
        window.config(bg="red")
        timer_label.config(text="Time's up!")
        num1_entry.config(state="disabled")
        num2_entry.config(state="disabled")
        num3_entry.config(state="disabled")
        num4_entry.config(state="disabled")
        num5_entry.config(state="disabled")
        guess_button.config(state="disabled")
        
def start():
    global num1, num2, num3, num4, num5
    global timer_seconds, timer_id, attempts
    window.config(bg="SystemButtonFace")

    if timer_id is not None:
     window.after_cancel(timer_id)
     timer_id = None

    if level_box.get() == "Easy":
        timer_seconds = 60
        attempts = 3

    elif level_box.get() == "Normal":
        timer_seconds = 90
        attempts = 4

    elif level_box.get() == "Hard":
        timer_seconds = 120
        attempts = 5

    if level_box.get() == "Easy":
        num4_entry.grid_remove()
        num5_entry.grid_remove()

    elif level_box.get() == "Normal":
        num4_entry.grid()
        num5_entry.grid_remove()

    elif level_box.get() == "Hard":
        num4_entry.grid()
        num5_entry.grid()
    

    attempts_label.config(text=f"Chances: {attempts}")
    timer_label.config(text=f"Time: {timer_seconds}") 
    message_label.config(text="")
    num1, num2, num3, num4, num5 = random.sample(range(10), 5)
    

    num1_entry.config(bg="white", state="normal")
    num2_entry.config(bg="white", state="normal")
    num3_entry.config(bg="white", state="normal")
    num4_entry.config(bg="white", state="normal")
    num5_entry.config(bg="white", state="normal")

    num1_entry.delete(0, END)
    num2_entry.delete(0, END)
    num3_entry.delete(0, END)
    num4_entry.delete(0, END)
    num5_entry.delete(0, END)

    guess_button.config(state="normal")

    countdown()

def guess():
    global attempts, timer_id

    if timer_seconds <= 0:
        return

    if attempts <= 0:
        return
    if level_box.get() == "Easy":
     entries = [num1_entry, num2_entry, num3_entry]

    elif level_box.get() == "Normal":
     entries = [num1_entry, num2_entry, num3_entry, num4_entry]

    else:
     entries = [num1_entry, num2_entry, num3_entry, num4_entry, num5_entry]

    for entry in entries:
     if entry.get() == "":
        message_label.config(text="Fill all boxes!")
        return
    for entry in entries:
      if not entry.get().isdigit():
        message_label.config(text="Only numbers allowed!")
        return

      if int(entry.get()) < 0 or int(entry.get()) > 9:
        message_label.config(text="Enter numbers 0 to 9!")
        return

    attempts -= 1
    attempts_label.config(text=f"Chances: {attempts}")
    if level_box.get() == "Easy":
     numbers = (num1, num2, num3)

    elif level_box.get() == "Normal":
     numbers = (num1, num2, num3, num4)

    else:
     numbers = (num1, num2, num3, num4, num5)
    guess1 = num1_entry.get()
    if int(guess1) == num1:
        num1_entry.config(bg="green")
    elif int(guess1) in numbers:
        num1_entry.config(bg="yellow")
    else:
        num1_entry.config(bg="red")

    guess2 = num2_entry.get()
    if int(guess2) == num2:
        num2_entry.config(bg="green")
    elif int(guess2) in numbers:
        num2_entry.config(bg="yellow")
    else:
        num2_entry.config(bg="red")

    guess3 = num3_entry.get()
    if int(guess3) == num3:
        num3_entry.config(bg="green")
    elif int(guess3) in numbers:
        num3_entry.config(bg="yellow")
    else:
        num3_entry.config(bg="red")

    if level_box.get() == "Normal" or level_box.get() == "Hard":
        guess4 = num4_entry.get()

        if int(guess4) == num4:
            num4_entry.config(bg="green")
        elif int(guess4) in numbers:
            num4_entry.config(bg="yellow")
        else:
            num4_entry.config(bg="red")

    if level_box.get() == "Hard":
        guess5 = num5_entry.get()

        if int(guess5) == num5:
            num5_entry.config(bg="green")
        elif int(guess5) in numbers:
            num5_entry.config(bg="yellow")
        else:
            num5_entry.config(bg="red")

    won = False

    if level_box.get() == "Easy":
        if int(guess1) == num1 and int(guess2) == num2 and int(guess3) == num3:
            won = True

    elif level_box.get() == "Normal":
        if int(guess1) == num1 and int(guess2) == num2 and int(guess3) == num3 and int(guess4) == num4:
            won = True

    elif level_box.get() == "Hard":
        if int(guess1) == num1 and int(guess2) == num2 and int(guess3) == num3 and int(guess4) == num4 and int(guess5) == num5:
            won = True

    if won:
        window.config(bg="green")
        message_label.config(text="Congratulations! You Won!")
        if timer_id is not None:
            window.after_cancel(timer_id)
            timer_id = None

        num1_entry.config(state="disabled")
        num2_entry.config(state="disabled")
        num3_entry.config(state="disabled")
        num4_entry.config(state="disabled")
        num5_entry.config(state="disabled")
        guess_button.config(state="disabled")
        return

    if attempts == 0:
        window.config(bg="red")
        message_label.config(text="Game Over! No more chances.")
        if timer_id is not None:
            window.after_cancel(timer_id)
            timer_id = None
        num1_entry.config(state="disabled")
        num2_entry.config(state="disabled")
        num3_entry.config(state="disabled")
        num4_entry.config(state="disabled")
        num5_entry.config(state="disabled")
        guess_button.config(state="disabled")
    

start_button = Button(window, text="start", command= start)
start_button.grid(row=0, column=1, pady=10, sticky="n")


guess_button = Button(window, text="guess", command= guess)
guess_button.grid(row=3, column=1, pady=10, sticky="s")

timer_label = Label(window, text="Time: 60")
timer_label.grid(row=4, column=1, pady=10)

attempts_label = Label(window, text="Chances: 3")
attempts_label.grid(row=5, column=1, pady=10)

level_box = Combobox(window, values=["Easy", "Normal", "Hard"], state="readonly")
level_box.grid(row=7, column=1, pady=10)
level_box.set("Easy")

message_label = Label(window, text="")
message_label.grid(row=6, column=1, pady=10)

window.mainloop()
