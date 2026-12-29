# Una celda de luz por cada punto del volumen de la sala.
capas = []
for x in range(24):
    celdas = []
    for y in range(14):
        for z in range(14):
            d = (y-6.5)**2 + (z-6.5+x*0.17)**2
            a = exp(-d/(6+x*0.5))
            celdas.append((x+0.5,y+0.5,z+0.5,"#ffad31",0.125*a))
    capas.append(celdas)

def dibuja(avance=1):
    camara(28, 24, 48, (12,7,6))
    caja3(12,7,-0.2,24,14,0.4,color="#36465e")
    caja3(12,14,7,24,0.3,14,color="#52627a")
    for y in [2,12]:
        caja3(0,y,7,0.3,4,14,color="#637287")
    for z in [2,12]:
        caja3(0,7,z,0.3,6,4,color="#637287")
    caja3(0,7,7,0.1,6,6,color="#ffd493",emite=0.68)
    for y in [4,7,10]:
        caja3(0.24,y,7,0.25,0.2,6.2,color="#35415a")
    for z in [4,7,10]:
        caja3(0.24,7,z,0.25,6.2,0.2,color="#35415a")
    lampara3(2,7,7,"#ffbd71",50)
    with grupo("luz"):
        for x in range(24):
            a = tramo(avance*24,x,x+1)
            if a > 0:
                cubos3(capas[x],lado=0.74,alfa=a,emite=0.43)
