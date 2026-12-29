def prueba():
    m=[[i+j for i in range(3)] for j in range(2)]
    return sum(v for fila in m for v in fila)==9 and any(v>1 for v in m[1]) and all(m[1])

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
