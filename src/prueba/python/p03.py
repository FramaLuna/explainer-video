def prueba():
    a=[2]
    a.insert(0,1)
    a.extend([3,4,3])
    a.reverse()
    return a.pop()==1 and a.count(3)==2 and a.index(4)==1

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
