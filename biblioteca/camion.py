# Camión de perfil. Avance lo desplaza y carga regula la opacidad del contenedor.
# muestra: avance 0.7
def contenedor(x,y,ancho,tono="#ffa942"):
    with mueve(x,y), escala(ancho/5):
        rect(0,0,5,2,color=tono)
        for i in range(15):
            rect(0.19+i*0.32,0.14,0.11,1.72,color="#23182b",alfa=0.23)
        for i in [0,4.84]:
            for j in [0,1.84]:
                rect(i,j,0.16,0.16,color="#ffe2a9")
def rueda(x,y,r):
    circulo(x,y,r,color="#101826",borde="#7f99af",ancho=2)
    circulo(x,y,r*0.5,color="#b5ced9")
    circulo(x,y,r*0.23,color="#35465a")
def camion(x,y,ancho,carga=1,tono="#ffa942"):
    with mueve(x,y), escala(ancho/7):
        rect(0,0.48,6.95,0.35,color="#7795ad")
        poligono([(5.2,0.8),(5.2,2.62),(6.35,2.62),(6.9,1.57),(6.9,0.8)],color="#dfedf0")
        poligono([(5.52,1.63),(5.52,2.41),(6.22,2.41),(6.65,1.63)],color="#275171")
        rect(6.68,1,0.22,0.19,color="#ffd565")
        for u in [0.6,1.56,4.72,6.25]:
            rueda(u,0.44,0.44)
        if carga>0:
            with opacidad(carga):
                contenedor(0,0.83,5,tono)
def dibuja(avance=0.5,carga=1,tono="#ffa942"):
    vista(0,14,0,7)
    linea(0,1.8,14,1.8,color="#61758a",ancho=4)
    camion(avance*4,1.8,10,carga,tono)
