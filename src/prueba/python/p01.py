from cuarto import ANCHO, pared as muro
def prueba(): return ANCHO==muro[-1]

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
