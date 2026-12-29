def media(*args): return sum(args)/len(args)
def prueba(): return media(*[2,4],6)==4

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
