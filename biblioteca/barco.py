# Carguero con filas de contenedores. Avance desplaza el casco, filas cero deja libre la cubierta.
# muestra: avance 0.7
import camion
def barco(x,y,ancho,filas=2,tono="#ec795e"):
    with mueve(x,y), escala(ancho/12):
        poligono([(0,1.6),(12,1.6),(10.8,0),(0.6,0)],color="#467997")
        poligono([(0.45,0.4),(11.1,0.4),(10.8,0),(0.6,0)],color=tono)
        rect(0.6,1.6,1.7,1.9,color="#daedf1")
        rect(0.35,3.3,2.2,0.55,color="#9cbdce")
        for i in range(5):
            rect(0.51+0.39*i,3.47,0.27,0.22,color="#21425b")
        rect(1,3.85,0.6,0.74,color=tono)
        rect(1,4.42,0.6,0.18,color="#95afc5")
        for i in range(8):
            circulo(1+i*0.58,1.07,0.09,color="#142944")
        for i in range(int(filas)):
            for j in range(4):
                camion.contenedor(2.8+j*2.05,1.62+i*0.83,2,["#ffb34f","#66d2b1",tono][(i+j*2)%3])
def dibuja(avance=0.5,filas=3,tono="#ec795e"):
    vista(0,16,0,8)
    rect(0,0,16,1.6,color="#194064")
    barco(avance*4,1.6,12,filas,tono)
