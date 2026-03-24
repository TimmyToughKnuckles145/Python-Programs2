from turtle import*
def kvadrat (a,n):
    if n<1:
        return
    else:
        for i in range (4):
            fd(a)
            lt(90)
            kvadrat(a/3,n-1)
