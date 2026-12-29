def prueba():
    q,r=divmod(125,60)
    return f"{q:02d}:{r:02d}"=="02:05" and "{:03d} {u}".format(7,u="km")=="007 km"

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
