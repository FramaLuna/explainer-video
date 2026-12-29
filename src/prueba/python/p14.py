def punto(x,y,r,color="verde"): return (x,y,r,color)
def prueba():
    puntos=[(3,4)]
    return punto(*puntos[0],0.1,**{"color":"azul"})==(3,4,0.1,"azul")

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
