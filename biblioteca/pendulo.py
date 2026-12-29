# Péndulo simple. Origen en el pivote, largo del hilo, ángulo y amplitud en grados desde la vertical, avance en ciclos de oscilación pequeña.
# muestra: avance 0.7
def pendulo(x,y,largo,angulo=20,color="#ffa959",amplitud=28):
    a = radians(angulo)
    u,v = x+largo*sin(a),y-largo*cos(a)
    pts = []
    for i in range(61):
        b = radians(amplitud*(i/30-1))
        pts.append((x+largo*sin(b),y-largo*cos(b)))
    camino(pts,color=color,ancho=3,alfa=0.5)
    linea(x,y,x,y-largo,color="tenue",ancho=2,raya=10)
    linea(x,y,u,v,color="tinta",ancho=5)
    linea(x-0.18*largo,y,x+0.18*largo,y,color="tenue",ancho=9)
    circulo(x,y,largo*0.034,color="tinta")
    circulo(u,v,largo*0.105,color=radial(color,mezcla(color,"#112238",0.45)),borde=color,ancho=4)
    circulo(u-largo*0.035,v+largo*0.04,largo*0.019,color="tinta")

def dibuja(avance=0,amplitud=28,color="#ffa959"):
    vista(-6,6,-6,0.65)
    pendulo(0,0,5,amplitud*cos(2*pi*avance),color,amplitud)
