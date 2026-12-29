# Área bajo y = altura · x^potencia en [0,1]. Avance llena los rectángulos, partes fija la cantidad y muestra indica el punto de evaluación de 0 a 1.
# muestra: avance 0.7
def riemann(x,y,tam,avance=0.7,partes=12,potencia=2,altura=1,muestra=0.5):
    with mueve(x,y), escala(tam):
        n=max(1,int(partes))
        for i in range(n):
            h=3.6*altura*((i+muestra)/n)**potencia
            f=tramo(avance*n,i,i+1)
            if f>0:
                rect(6*i/n,0,6/n,h*f,color=mezcla("#177399","#59e6cf",i/n),borde="#111c2d",ancho=2)
                linea(6*i/n,h*f,6*(i+1)/n,h*f,color="tinta",ancho=3)
        flecha(-0.25,0,6.5,0,color="tinta",ancho=3)
        flecha(0,-0.25,0,4.1,color="tinta",ancho=3)
        camino([(6*i/120,3.6*altura*(i/120)**potencia) for i in range(121)],color="#ffd065",ancho=6)

def dibuja(avance=0.7,partes=12,potencia=2,altura=1,muestra=0.5):
    vista(-1,7,-0.4,4.3)
    riemann(0,0,1,avance,partes,potencia,altura,muestra)
