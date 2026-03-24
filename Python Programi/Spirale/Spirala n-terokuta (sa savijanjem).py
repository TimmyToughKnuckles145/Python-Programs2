from turtle import*
n=int(input('Unesi broj stranica geometrijskog lika: '))
def spirala (a, k):
    if a<10:
        return
    else:
        spirala(a-k,k)
        fd(a)
        lt(360/n)
lt(10)
