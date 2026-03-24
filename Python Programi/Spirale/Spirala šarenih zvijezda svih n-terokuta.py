from turtle import *
from random import randint
boja = ['red', 'blue', 'green']
def n_terokut(n, velicina):
    ind = randint(0, len(boja)-1)
    color(boja[ind], boja[ind])
    begin_fill()
    for i in range(n):
        fd(velicina)
        rt(360/n)
    end_fill()
def spirala(a, k, n):
    n_terokut(n, 30)
    fd(a)
    rt(2*360/n)
    if a < 10:
        return
    else:
        spirala(a - k, k, n)
speed(1000)
