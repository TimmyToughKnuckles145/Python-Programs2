from turtle import*
lt(90)
def stablo (a,kut):
    if a<5:
        return
    else:
        fd(a)
        lt(kut)
        stablo(a/2,kut)
        rt(2*kut)
        stablo(a/2,kut)
        lt(kut)
        bk(a)

# a --> duljina stranica
# kut --> kut
