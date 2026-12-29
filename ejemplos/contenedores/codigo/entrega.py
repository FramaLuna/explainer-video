import camion
import puerto
def dibuja(avance=0,carga=1):
    vista(0,14,0,7)
    linea(0,1.8,14,1.8,color="#61758a",ancho=4)
    with mueve(avance*3,1.8), escala(1.42):
        camion.camion(0,0,7,carga)
        with opacidad(1-carga):
            for i in range(10):
                puerto.bulto(0.27+i%5*0.92,0.89+int(i/5)*0.86,i)
