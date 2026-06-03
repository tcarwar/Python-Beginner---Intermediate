import tkinter
import random
window = tkinter.Tk()
window.geometry("300x400")
window.title("Guess the number")
window.config(bg="#a8a8a8")

attempts=0
secret_number=random.randint(0,100)

def check_number():
    global attempts
    user_number=int(entry.get())
    if user_number<secret_number:
        label_2["text"]="Your number is less than my number"
    elif user_number>secret_number:
        label_2["text"]="Your number is more than my number"
    elif user_number==secret_number:
        label_2["text"]=f"You guessed my secret number in {attempts} attempts!"
    entry.delete(0,"end")
    attempts=attempts+1

def surrender(): 
    label_2["text"]=f"My secret number was {secret_number}"
    enter_btn.config(state="disabled")

entry=tkinter.Entry(window,text="0",bg="#a8a8a8")
entry.place(x= 95,y=160)
entry.focus_set()


label=tkinter.Label(window,text="Guess a number to guess my secret number",bg="#a8a8a8")
label.place(x=0,y=115)


label_2=tkinter.Label(window,text="Hint: (It's between 1-100)",bg="#a8a8a8")
label_2.place(x=0,y=135)


enter_btn=tkinter.Button(window,text="enter",bg="#a8a8a8",command=check_number)
enter_btn.place(x=125,y=200)

surrender_2=tkinter.Button(window,text="Give up?",bg="#a8a8a8",command=surrender)
surrender_2.place(x=200,y=300)























window.mainloop()