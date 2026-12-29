def prueba():
    puntos=[(x,y) for x in range(4) for y in range(x) if y>0]
    return puntos==[(2,1),(3,1),(3,2)]

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
