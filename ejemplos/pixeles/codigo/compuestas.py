import capas3
import raster
import muestreo
import subpixeles
import brazo2
import procesador3
import lectura
import insercion
import rebotes
import piramide3

def dibuja(avance=0.7,par=0):
    vista(-9,9,-4,4)
    if par==0:
        camara(55,27,24,(0,0,0),30)
        procesador3.procesador3(0,-5,0,0.65,avance)
        piramide3.piramide3(0,5,0,0.6,avance)
    if par==1:
        raster.raster(-4.5,0,0.55,avance)
        muestreo.muestreo(4.5,0,0.55,avance)
    if par==2:
        lectura.lectura(-4.5,0,0.55,avance)
        insercion.insercion(4.5,0,0.55,avance)
    if par==3:
        subpixeles.subpixeles(-4.5,0,0.55,avance)
        brazo2.brazo2(2,-0.9,0.65,avance)
    if par==4:
        camara(66,15,21,(0,0,0),30)
        capas3.capas3(0,-5,0,0.65)
        rebotes.rebotes_luz(4.5,0,0.55,avance)