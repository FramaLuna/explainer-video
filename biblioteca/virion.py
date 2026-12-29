# Virus envuelto en corte. espiculas cuenta las proteínas de superficie, avance gira el conjunto, tono colorea las espículas.
# muestra: avance 0.7
def virion(x=0,y=0,tam=1,avance=0.7,espiculas=19,tono="#ff9778"):
    with mueve(x,y), escala(tam), gira(90*avance):
        with grupo("envoltura"):
            circulo(0,0,2.56,color=radial("#502952","#20304b"),borde="#75cbca",ancho=9)
            for i in range(60):
                circulo(2.39*cos(i*pi/30),2.39*sin(i*pi/30),0.092,color="#4d8b95")
        with grupo("genoma"):
            camino([((1.55+0.31*sin(i*0.53))*cos(i*0.059),(1.55+0.31*sin(i*0.53))*sin(i*0.059)) for i in range(101)],color="#e8b3fe",ancho=7)
            camino([(0.83*cos(i*0.12),0.76*sin(i*0.32)) for i in range(44)],color="#e8b3fe",ancho=7)
        for i in range(int(espiculas)):
            with gira(360*i/espiculas):
                linea(0,2.53,0,3.13,color=tono,ancho=9)
                for j in [-1,0,1]:
                    circulo(j*0.18,3.23-abs(j)*0.09,0.15,color=tono)
def dibuja(avance=0.7,espiculas=19,tono="#ff9778"):
    vista(-3.8,3.8,-3.8,3.8)
    virion(0,0,1,avance,espiculas,tono)