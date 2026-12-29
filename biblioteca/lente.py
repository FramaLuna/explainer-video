# Lente delgada convergente. Centro, semialtura, distancia focal positiva, cantidad impar de rayos paralelos y avance del frente entre 0 y 1.
# muestra: avance 0.7
def lente(x,y,radio,focal,rayos=5,avance=1,color="#ffd47d"):
    with mueve(x,y):
        linea(-1.4*focal,0,1.6*focal,0,color="tenue",ancho=2,raya=9)
        pts = []
        for lado in [-1,1]:
            for i in range(41):
                t = lado*(i/20-1)
                pts.append((lado*radio*0.22*(1-t*t),t*radio))
        poligono(pts,color="#285473",borde="#74d3ea",ancho=4)
        for i in range(int(rayos)):
            h = radio*0.84*(2*i/max(1,rayos-1)-1)
            u = -1.35+2.85*avance
            linea(-1.35*focal,h,min(0,u)*focal,h,color=color,ancho=4)
            if u>0:
                linea(0,h,u*focal,(1-u)*h,color=color,ancho=4)
        circulo(focal,0,0.05*radio,color="tinta")
        texto(focal,-0.22*radio,"F",tam=36)

def dibuja(avance=1,focal=3.6,rayos=5,color="#ffd47d"):
    vista(-1.5*focal,1.65*focal,-2.55,2.55)
    lente(0,0,2.2,focal,rayos,avance,color)
