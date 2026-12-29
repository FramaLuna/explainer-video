def prueba():
    puntos=[(1,3),(2,1),(3,1)]
    puntos.sort(key=lambda p:p[1])
    return puntos==[(2,1),(3,1),(1,3)] and sorted(puntos,reverse=True)[0]==(3,1)

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
