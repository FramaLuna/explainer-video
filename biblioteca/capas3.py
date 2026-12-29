# Dos triángulos opacos en profundidad. avance lleva la cámara de perfil a frente, separacion abre las capas giro añade grados y segundo=0 oculta el celeste.
# muestra: avance 0.7
def capas3(x,y,z,tam, separacion=2, segundo=1):
    for lado in [-1,1]:
        if lado==1 and segundo==0:
            continue
        c="#ff9947" if lado==-1 else "#47d4ee"
        puntos=[(x+lado*separacion*tam,y+lado*b*tam,z+h*tam) for b,h in [(-2,-2.8),(5.8,-2.8),(2,3.3)]]
        malla3(puntos,[(0,1,2)],[c])
        for i in range(3):
            tubo3([puntos[i],puntos[(i+1)%3]],0.036*tam,color=c,emite=0.6)
            esfera3(puntos[i][0],puntos[i][1],puntos[i][2],0.105*tam,color=c,emite=0.5)

def dibuja(avance=0.6,separacion=2,segundo=1,giro=0):
    camara(12+78*avance+giro,14*(1-avance),19,(0,0,0),30)
    capas3(0,0,0,1,separacion,segundo)
