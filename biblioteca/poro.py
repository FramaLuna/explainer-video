# Canal iónico 3D en corte. apertura de 0 a 1, avance del ion hacia adentro de 0 a 1, giro y altura en grados.
# muestra: avance 0.34
def poro(x=0,y=0,z=0,tam=1,apertura=1,avance=0.34,tono="#ffbe55"):
    with mueve3(x,y,z), escala3(tam):
        for lado in [-1,1]:
            for i in range(6):
                u=lado*(1.68+i*0.64)
                cilindro3(u,0,0,0.14,1.54,color="#336378")
                for s in [-1,1]:
                    esfera3(u,0,s*0.78,0.304,color="#62cabc")
            with grupo("canal"):
                for j in range(2):
                    u=lado*(0.49+0.39*apertura)
                    tubo3([(lado*1.02,j*0.61,-1.15),(u,j*0.61,-0.23),(u,j*0.61,0.23),(lado*1.02,j*0.61,1.15)],0.46,color="#7877ca")
                    for s in [-1,1]:
                        esfera3(lado*1.02,j*0.61,s*1.15,0.46,color="#a49df6")
        with grupo("ion"):
            esfera3(0,0.15,2.64-5.28*avance,0.32,color=tono)
def dibuja(apertura=1,avance=0.34,giro=0,altura=14,tono="#ffbe55"):
    camara(giro,altura,11,mira=(0,0,0),abertura=34)
    poro(0,0,0,1,apertura,avance,tono)