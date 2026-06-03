import tkinter
window=tkinter.Tk()
window.geometry("300x400")
window.title("Calculator")
window.config(bg="#9c9b9b")

def add():
    n1=entry1.get()
    n2=entry2.get()
    n1=int(n1)
    n2=int(n2)
    sum=n1+n2
    print("The sum is: ",sum)
    entry3.delete(0,"end")
    entry3.insert(0,sum)

def sub():
    n1=entry1.get()
    n2=entry2.get()
    n1=int(n1)
    n2=int(n2)
    sum=n1-n2
    print("The difference is: ",sum)
    entry3.delete(0,"end")
    entry3.insert(0,sum)

def mul():
    n1=entry1.get()
    n2=entry2.get() 
    n1=int(n1)
    n2=int(n2)
    sum=n1*n2
    print("The product is: ",sum)
    entry3.delete(0,"end")
    entry3.insert(0,sum)

def div():
    n1=entry1.get()
    n2=entry2.get() 
    n1=int(n1)
    n2=int(n2)
    sum=n1/n2
    print("The dividend is: ",sum)
    entry3.delete(0,"end")
    entry3.insert(0,sum)

entry1=tkinter.Entry(window)
entry1.place(x=87,y=25)

entry2=tkinter.Entry(window)
entry2.place(x=87,y=70)

add_btn=tkinter.Button(window,text="+",width=5,command=add)
add_btn.place(x=90,y=150)

sub_btn=tkinter.Button(window,text="-",width=5,command=sub)
sub_btn.place(x=160,y=150)

mul_btn=tkinter.Button(window,text="x",width=5,command=mul)
mul_btn.place(x=90,y=200)

div_btn=tkinter.Button(window,text="/",width=5,command=div)
div_btn.place(x=160,y=200)

entry3=tkinter.Entry(window)
entry3.place(x=87,y=300)



window.mainloop()