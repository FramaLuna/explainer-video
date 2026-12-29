# Ángulo central. Grados fija la apertura final, avance la fracción recorrida y radio la longitud de los lados.
# muestra: avance 0.7
def angulocentral(x,y,tam,avance=0.7,grados=155,radio=1.85):
    with mueve(x,y), escala(tam):
        a=radians(grados*avance)
        pts=[(radio*cos(i*a/120),radio*sin(i*a/120)) for i in range(121)]
        circulo(0,0,radio,relleno=False,borde="#54647e",ancho=3)
        poligono([(0,0)]+pts,color="#65d5ff",alfa=0.15)
        camino(pts,color="#65d5ff",ancho=7)
        for u,v in [pts[0],pts[-1]]:
            linea(0,0,u,v,color="tinta",ancho=5)
            circulo(u,v,0.078,color="#65d5ff")
        camino([(0.3*u,0.3*v) for u,v in pts],color="#ffd065",ancho=5)
        texto(0.64*radio*cos(a/2),0.64*radio*sin(a/2),f"{grados*avance:.1f}°",tam=46,color="#ffd065")
        circulo(0,0,0.06,color="#ffd065")

def dibuja(avance=0.7,grados=155,radio=1.85):
    vista(-4,4,-2.3,2.3)
    angulocentral(0,0,1,avance,grados,radio)
