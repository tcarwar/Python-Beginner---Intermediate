import tkinter
window=tkinter.Tk()
window.geometry("300x400")
window.title("increase")
window.config(bg="#a8a8a8")

number=0
def increase() :
    global number
    number=number+1
    label["text"]=number


label=tkinter.Label(window,text="0",bg="#a8a8a8")
label.place(x=150,y=50)



increase_btn=tkinter.Button(window,text="Increase",bg="#a8a8a8",command=increase)
increase_btn.place(x=130,y=100)

window.mainloop()