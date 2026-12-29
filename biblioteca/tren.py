# Tren de carga con número de vagones, avance sobre el riel y tono de los contenedores.
# muestra: avance 0.7
import camion
def tren(x,y,ancho,vagones=3,tono="#ffb047"):
    with mueve(x,y), escala(ancho/(5.5*vagones+4)):
        for i in range(int(vagones)):
            camion.contenedor(i*5.5,1,5,tono)
        u=vagones*5.5
        rect(0,0.56,u+4,0.44,color="#94aebb")
        rect(u,1,4,1.5,color="#58c5ab")
        rect(u+2,2,2,1.5,color="#58c5ab")
        rect(u+2.23,2.54,1.58,0.77,color="#254258")
        for i in range(int(vagones)+1):
            for j in [0.7,3.3]:
                camion.rueda(i*5.5+j,0.4,0.4)
def dibuja(avance=0.5,vagones=2,tono="#ffb047"):
    vista(0,20,0,10)
    linea(0,3,20,3,color="#94aebb",ancho=6)
    tren(avance*4,3,16,int(vagones),tono)
