from turtle import*
def trokut (a,n):
    if n<1:
        return
    else:
        for i in range (3):
            fd(a)
            lt(360/3)
            trokut(a/3,n-1)
