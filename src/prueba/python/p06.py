def prueba():
    x={"a":1}
    x.update({"b":2})
    x.setdefault("c",3)
    return x.pop("a")==1 and x=={"c":3,"b":2}

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
