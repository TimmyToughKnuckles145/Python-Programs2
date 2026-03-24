from turtle import*
def kvadrat(a):
    for i in range(4):
        fd(a)
        lt(360/4)
def niz(a,k):
    if a<10:
        return
    else:
        niz(a-k,k)
        kvadrat(a)

        
