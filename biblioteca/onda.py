# Onda transversal viajera. Ancho, amplitud, ciclos espaciales y avance en períodos hacia la derecha. La marca sigue un punto del medio.
# muestra: avance 0.7
def onda(x,y,ancho,amplitud,ciclos=2,avance=0,color="#60dce9",marca=0.42):
    linea(x,y,x+ancho,y,color="tenue",ancho=2)
    pts = []
    for i in range(241):
        t = i/240
        pts.append((x+t*ancho,y+amplitud*sin(2*pi*(t*ciclos-avance))))
    camino(pts,color=color,ancho=6)
    u = x+marca*ancho
    v = y+amplitud*sin(2*pi*(marca*ciclos-avance))
    linea(u,y-amplitud,u,y+amplitud,color="#ffb35d",ancho=3,raya=8)
    circulo(u,v,0.014*ancho,color="#ffb35d",borde="tinta",ancho=3)

def dibuja(avance=0,amplitud=1.7,ciclos=2,color="#60dce9",marca=0.42):
    vista(-0.5,12.5,-3.5,3.5)
    onda(0,0,12,amplitud,ciclos,avance,color,marca)
