from turtle import*
def spirala (a, k):
    if a<10:
        return
    else:
        spirala(a-k,k)
        fd(a)
        lt(120)
