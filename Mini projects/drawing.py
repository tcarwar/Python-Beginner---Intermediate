import tkinter
import random
import time
window = tkinter.Tk()
window.geometry("650x500")
window.title("Guess the number")
window.config(bg="#b85757")

canvas=tkinter.Canvas(window,height=500,width=500,bg="#ffffff")
canvas.place(x=0,y=0)

colors=["blue","red","yellow","green","purple","pink"]



def circle_func():
    random_1=random.randint(0,480)
    random_2=random.randint(0,480)
    size=random.randint(1,100)
    canvas.create_oval(random_1, random_2 ,random_1+size, random_2+size, fill=random.choice(colors))





circle_btn=tkinter.Button(window,width=17,text="Draw a circle",bg="#1000F3",command=circle_func)
circle_btn.place(x=510,y=20)



def oval_func():
    x=random.randint(0,480)
    y=random.randint(0,480)
    size_1=random.randint(1,100)
    size_2=random.randint(1,100)
    canvas.create_oval(x,y,x+size_1,y+size_2, fill=random.choice(colors))





oval_btn=tkinter.Button(window,width=17,text="Draw a oval",bg="#00f179",command=oval_func)
oval_btn.place(x=510,y=120)




def square_func():
    x=random.randint(0,480)
    y=random.randint(0,480)
    size_1=random.randint(1,100)
    canvas.create_rectangle(x,y,x+size_1,y+size_1, fill=random.choice(colors))



def draw_rectangle():
    x=random.randint(0,480)
    y=random.randint(0,480)
    size_1=random.randint(1,100)
    canvas.create_rectangle(x,y,x+size_1+y+size_1, fill=random.choice(colors))

square_btn=tkinter.Button(window,width=17, text="Draw square",bg="#fffb00",command=square_func)
square_btn.place(x=510,y=220)




def circle_inf():
    while True:
        circle_func()
        time.sleep(0.5)
        window.update()



infinite_circle_btn=tkinter.Button(window,width=17,text="Make infinite circles",bg="#8400ff",command=circle_inf)
infinite_circle_btn.place(x=510,y=320)


def animate():
    color=random.choice(colors)
    d=random.randint(1,100)
    x=random.randint(0,500-d)
    y=random.randint(0,500-d)
    circle=canvas.create_oval(x,y,x+d,y+d, fill=color)
    dx=2
    dy=2
    while True: 
        coords=canvas.coords(circle)
        left=coords[0]
        top=coords[1]
        right=coords[2]
        bottom=coords[3]
        if left <=0 or right>=500:
            dx=-dx
        if top<=0 or bottom>=500:
            dy=-dy
        print(coords[0],coords[1],coords[2],coords[3])
        canvas.move(circle,dx,dy)
        time.sleep(0.01)
        window.update()


animation_btn=tkinter.Button(window,width=17,text="Animation",bg="#FF0000",command=animate)
animation_btn.place(x=510,y=420)



















window.mainloop() 