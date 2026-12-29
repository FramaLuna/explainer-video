# Resorte helicoidal horizontal. Largo y radio en unidades del dibujo, espiras enteras, avance en ciclos y amplitud de la elongación.
# muestra: avance 0.7
def bobina(x,y,largo,radio=1,espiras=9,color="#65d7e9"):
    for i in range(int(espiras)):
        for mitad in range(2):
            pts = []
            for j in range(19):
                t = i+mitad*0.5+j/36
                pts.append((x+largo*t/espiras+0.23*radio*sin(2*pi*t),y+radio*cos(2*pi*t)))
            camino(pts,color=mezcla(color,"#132035",0.55*mitad),ancho=mundo(0.11*radio))
    for extremo in [x,x+largo]:
        linea(extremo,y-radio*1.2,extremo,y+radio*1.2,color="tinta",ancho=mundo(0.12*radio))

def dibuja(avance=0,amplitud=2,espiras=9,color="#65d7e9"):
    vista(-1,14,-4,4)
    largo = 8+amplitud*cos(2*pi*avance)
    linea(0,-1.3,13,-1.3,color="tenue",ancho=4)
    bobina(0,0,largo,1,espiras,color)
    rect(largo+0.07,-1.24,2.5,2.48,color="#d6843a",borde="#ffbe72",ancho=4,radio=0.17)
    circulo(largo+1.32,0,0.18,color="tinta")
