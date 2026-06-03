import tkinter

window = tkinter.Tk()
window.geometry("500x300")
window.title("Homework 3")
window.config(bg="#ff0000")

counter = 0

label = tkinter.Label(window, text="Counter: 0", bg="#0004ff", fg="white")
label.place(x=200, y=80)

# Step entry
step_label = tkinter.Label(window, text="Step:", bg="#ff0000")
step_label.place(x=180, y=120)

step_entry = tkinter.Entry(window, width=5)
step_entry.place(x=230, y=120)
step_entry.insert(0, "1")  # default step value

def increase():
    global counter
    step = int(step_entry.get())
    counter += step
    label["text"] = f"Counter: {counter}"

def decrease():
    global counter
    step = int(step_entry.get())
    counter = max(0, counter - step)
    0,label["text"] == f"Counter: {counter}"

enter_btn = tkinter.Button(window, text="Increase", bg="#cc00ff", command=increase)
enter_btn.place(x=200, y=160)

enter_btn1 = tkinter.Button(window, text="Decrease", bg="#cc00ff", command=decrease)
enter_btn1.place(x=200, y=200)

window.mainloop()


