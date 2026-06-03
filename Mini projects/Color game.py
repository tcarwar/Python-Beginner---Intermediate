import tkinter
import random

colors=["blue","red","purple","yellow","green","orange","black","pink","white","brown"]
correct=0
incorrect=0
time=30
timer_started=False  # NEW FLAG

def generate():
    word["text"]=random.choice(colors)
    word["fg"]=random.choice(colors)

def timer():
    global time
    if time > 0:
        time -= 1
        time_label["text"] = f"Timer: {time}"
        time_label.after(1000, timer)

def start_timer(event):
    global timer_started
    if not timer_started:
        timer_started = True
        timer()  # start countdown

def check(event):
    global correct, incorrect, time
    if time>0:

        actual_color = word["fg"]
        user_color = entry.get().lower()

        if user_color == actual_color:
            correct += 1
            print("correct")
        else:
            incorrect += 1
            print("incorrect")
        generate()
        entry.delete(0, "end")

        correct_label["text"] = f"Correct: {correct}"
        incorrect_label["text"] = f"Incorrect: {incorrect}"

window = tkinter.Tk()
window.geometry("300x400")
window.title("Color game")
window.config(bg="#a8a8a8")

instructions = tkinter.Label(window, text="Please enter the color (not the word)!", bg="#a8a8a8")
instructions.place(x=20, y=10)

correct_label = tkinter.Label(window, text="Correct: 0", bg="#a8a8a8")
correct_label.place(x=10, y=140)

incorrect_label = tkinter.Label(window, text="Incorrect: 0", bg="#a8a8a8")
incorrect_label.place(x=10, y=180)

time_label = tkinter.Label(window, text="Timer: 30", bg="#a8a8a8")
time_label.place(x=120, y=50)

word = tkinter.Label(window, text="color", font=("Arial", 40), bg="#a8a8a8")
word.place(x=30, y=250)

entry = tkinter.Entry(window)
entry.place(x=85, y=350)
entry.focus_set()

generate()

window.bind("<Key>", start_timer)   # Start timer on ANY key
window.bind("<Return>", check)      # Enter to submit

window.mainloop()
