from tkinter import*
from turtle import*
def nterokut():
    a=int(unos.get())
    n=int(unos2.get())
    for i in range(n):
        fd(a)
        lt(360/n)
prozor1=Tk()
gumb=Button(prozor1,text='nterokut',command=nterokut)
gumb.place(x=75,y=50,width=80)
tk1=Label(prozor1,text='Crtanje nterokuta')
tk1.place(x=45,y=10)
tk2=Label(prozor1,text='Unesi duljinu stranice: ')
tk2.place(x=5,y=100)
unos=Entry(prozor1,width=8)
unos.place(x=130,y=100)
tk3=Label(prozor1,text='Unesi broj stranica: ')
tk3.place(x=5,y=130)
unos2=Entry(prozor1,width=8)
unos2.place(x=130,y=130)
