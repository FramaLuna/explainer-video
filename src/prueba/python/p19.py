datos=lee("datos.csv")
doc=lee_json("datos.json")
def prueba(): return datos[0][0]==10 and doc["valor"]==5

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
