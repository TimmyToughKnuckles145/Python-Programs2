from turtle import*
def peterokut(a):
    for i in range(5):
        fd(a)
        lt(360/5)
def niz(a,k):
    if a<10:
        return
    else:
        niz(a-k,k)
        peterokut(a)
