from tkinter import*
from turtle import*
def nterokut(n):
    a=int(unos.get())
    for i in range(n):
        fd(a)
        lt(360/n)
prozor1=Tk()
Label(prozor1,text='Crtanje nterokuta (3-9)').place(x=40,y=10)
Label(prozor1,text='Unesi duljinu stranice: ').place(x=5,y=100)
unos=Entry(prozor1,width=8)
unos.place(x=130,y=100)
Button(prozor1,text='trokut',command=lambda:nterokut(3)).place(x=10,y=50,width=60)
Button(prozor1,text='cetverokut',command=lambda:nterokut(4)).place(x=80,y=50,width=70)
Button(prozor1,text='peterokut',command=lambda:nterokut(5)).place(x=160,y=50,width=70)
Button(prozor1,text='sesterokut',command=lambda:nterokut(6)).place(x=10,y=75,width=70)
Button(prozor1,text='sedmerokut',command=lambda:nterokut(7)).place(x=90,y=75,width=80)
Button(prozor1,text='osmerokut',command=lambda:nterokut(8)).place(x=180,y=75,width=80)
Button(prozor1,text='deveterokut',command=lambda:nterokut(9)).place(x=90,y=125,width=90)
