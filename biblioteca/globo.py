# Tierra 3D de Natural Earth. Giro en grados sobre el eje polar, avance equivale a una vuelta.
# muestra: avance 0.7
geo = lee_json("relieve.json")
def globo(x,y,z,radio,giro=0,tono="#6cddaf"):
    with mueve3(x,y,z), escala3(radio), gira3(giro,[0,0,1]):
        esfera3(0,0,0,0.995,color="#2467a2")
        malla3(geo[0],geo[1],color=tono)
def dibuja(avance=0.15,altura=20,tono="#6cddaf"):
    camara(0,altura,3.7,[0,0,0],38)
    globo(0,0,0,1,360*avance,tono)
