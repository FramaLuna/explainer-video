# Polea fija. Radio de la rueda, recorrido positivo si baja la carga izquierda, avance de 0 a 1 y color de la cuerda.
# muestra: avance 0.7
def polea(x,y,radio,recorrido=0,color="#f7bf62"):
    r = radio
    circulo(x,y,0.94*r,color="#243c55",borde="#81dce4",ancho=5)
    for i in range(5):
        a = 2*pi*i/5+recorrido/r
        linea(x,y,x+0.82*r*cos(a),y+0.82*r*sin(a),color="#54859e",ancho=mundo(0.14*r))
    circulo(x,y,0.21*r,color="#112030",borde="tinta",ancho=4)
    pts = [(x+r*cos(pi*i/50),y+r*sin(pi*i/50)) for i in range(51)]
    camino(pts,color=color,ancho=mundo(0.07*r))
    for lado in [-1,1]:
        u,v = x+lado*r,y-2.2*r+lado*recorrido
        linea(u,y,u,v,color=color,ancho=mundo(0.07*r))
        rect(u-0.52*r,v-r,1.04*r,r,radio=0.08*r,color=mezcla("#162336",color,0.45),borde=color,ancho=3)
        circulo(u,v,0.085*r,color="tinta")

def dibuja(avance=0.25,color="#f7bf62"):
    vista(-5.4,5.4,-4.65,1.4)
    polea(0,0,1,2*avance-1,color)
