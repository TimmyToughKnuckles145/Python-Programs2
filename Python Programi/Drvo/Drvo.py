from turtle import*
lt(90)
def stablo(a,n,kut):
    if n<1:
        return
    else:
        fd(a)
        lt(kut)
        stablo(a,n-1,kut)
        rt(2*kut)
        stablo(a,n-1,kut)
        lt(kut)
        bk(a)

# a --> dužina stranice
# n --> broj stabala
# kut --> kut (30, 60, 90 stupnjeva...)
