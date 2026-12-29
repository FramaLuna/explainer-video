def f(x): return [x,-x]
def prueba():
    x=-1
    a=f(x)
    return a[0]==f(x)[0] and f(0)[0]==0 and (3 if False else-x)==1

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
