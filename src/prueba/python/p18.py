def prueba():
    t=2.5
    return min(1,t-1,4-t)==1 and max(["a","dos","un"],key=len)=="dos" and min(-3,1,key=abs)==1

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
