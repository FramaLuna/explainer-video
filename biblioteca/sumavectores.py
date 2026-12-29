# Suma de vectores. Primero y segundo son pares cartesianos. Avance traslada la segunda flecha y revela la resultante.
# muestra: avance 0.7
def sumavectores(x,y,tam,avance=0.7,primero=[3,1],segundo=[-1,2]):
    with mueve(x,y), escala(tam):
        a,b=primero
        c,d=segundo
        t=tramo(avance,0,0.6)
        for i in range(-2,5):
            linea(i,-1,i,4,color="#394761",ancho=2)
            if i>=-1:
                linea(-2,i,4,i,color="#394761",ancho=2)
        linea(c,d,a+c,b+d,color="#65d5ff",ancho=3,alfa=0.45)
        flecha(0,0,a,b,color="#65d5ff",ancho=7)
        flecha(0,0,c,d,color="#ff83ad",ancho=5,alfa=0.33)
        flecha(a*t,b*t,a*t+c,b*t+d,color="#ff83ad",ancho=7)
        flecha(0,0,a+c,b+d,color="#ffd065",ancho=8,alfa=tramo(avance,0.5,0.8))
        circulo(0,0,0.09,color="tinta")

def dibuja(avance=0.7,primero=[3,1],segundo=[-1,2]):
    vista(-4,6,-1.4,4.4)
    sumavectores(0,0,1,avance,primero,segundo)
