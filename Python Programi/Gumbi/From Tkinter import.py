from tkinter import*
from turtle import*
prozor=Tk()
prozor.title('Ancićev Python')
prozor.geometry('220x150')
prozor.config(bg='gold')
def Kvadrat():
    for i in range (4):
        fd(100)
        lt(90)
gumb=Button(prozor,text='Kvadrat',bg='brown',command=Kvadrat)
gumb.place(x=75,y=30,width=60,height=30)

def Trokut():
    for i in range(3):
        fd(100);lt(360/3)
gumb=Button(prozor,text='Trokut',bg='grey',command=Trokut)
gumb.place(x=75,y=60,width=60,height=30)

def Peterokut():
    for i in range (5):
        fd(100);lt(360/5)
gumb=Button(prozor,text='Peterokut',bg='Cyan',command=Peterokut)
gumb.place(x=75,y=90,width=60,height=30)

def Šesterokut():
    for i in range (6):
        fd(100);lt(360/6)
gumb=Button(prozor,text='Šesterokut',bg='orange',command=Šesterokut)
gumb.place(x=75,y=120,width=60,height=30)






