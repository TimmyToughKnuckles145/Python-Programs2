from turtle import *

def nterokut(a,d,n):
    if d<1:
        return
    else:
        for i in range(n):
            fd(a)
            lt(360/n)
            nterokut(a/3,d-1,n)
speed(1000)
