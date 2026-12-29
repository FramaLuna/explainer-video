def prueba():
    cuadrados={i:i*i for i in range(4)}
    return {v for k,v in cuadrados.items() if k%2}=={1,9}

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
