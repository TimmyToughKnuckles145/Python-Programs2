from turtle import*
def šesterokut(a):
    for i in range(6):
        fd(a)
        lt(360/6)
def niz(a,k):
    if a<10:
        return
    else:
        niz(a-k,k)
        šesterokut(a)
