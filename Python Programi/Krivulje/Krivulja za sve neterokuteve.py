from turtle import*
def kriv(a,n):
    if (n==0):
        fd(a)
    else:
        kriv(a/3.0, n-1)
        lt(60)
        kriv(a/3.0, n-1)
        rt(120)
        kriv(a/3.0, n-1)
        lt(60)
        kriv(a/3.0, n-1)
        
def koch (a,n,x):
    for i in range (x):
        kriv(a,n)
        rt(360/x)
