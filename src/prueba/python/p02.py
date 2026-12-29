from cuarto import *
import cuarto as q
def prueba(): return doble(ANCHO)==q.doble(3)

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
