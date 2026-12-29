def prueba():
    a={1,2,2}
    a.add(3)
    a.discard(1)
    return a==set([3,2]) and (a|{1})-{2}=={3,1} and (a&{3})=={3}

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
