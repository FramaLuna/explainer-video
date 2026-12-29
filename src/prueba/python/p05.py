def prueba():
    t="  uno dos   tres ".strip().upper()
    return t.startswith("UNO") and "-".join(t.split()).replace("DOS","2")=="UNO-2-TRES"

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
