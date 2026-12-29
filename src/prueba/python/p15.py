def contador(paso):
    valor=0
    def siguiente():
        nonlocal valor
        valor+=paso
        return valor
    return siguiente
def prueba():
    a=contador(2)
    return a()==2 and a()==4

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
