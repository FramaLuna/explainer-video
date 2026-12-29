import barco as b
def prueba():
    vista(-8,8,-5,5)
    b.barco(0,0,10)
    return mundo(0.01,minimo=34)==34

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
