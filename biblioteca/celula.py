# Célula animal. avance rota las mitocondrias alrededor del núcleo, cantidad las cuenta, tono pinta la membrana.
# muestra: avance 0.7
def celula(x=0,y=0,tam=1,avance=0.7,cantidad=6,tono="#65e1c5"):
    with mueve(x,y), escala(tam):
        with grupo("membrana"):
            contorno=[]
            for i in range(100):
                a=i*pi/50
                r=1+0.044*sin(5*a+avance)+0.039*cos(3*a)
                contorno.append((5.2*r*cos(a),3.54*r*sin(a)))
            poligono(contorno,color=radial("#274763","#153140"),borde=tono,ancho=6)
        for i in range(85):
            a=i*2.4
            r=sqrt((i+1)/90)
            circulo(4.9*r*cos(a),3.34*r*sin(a),0.05+0.02*cos(i),color="#81baa9",alfa=0.48)
        with grupo("reticulo"):
            for j in range(4):
                camino([(-0.6+(1.64+j*0.2)*cos(i/13-1.3),(1.5+j*0.17)*sin(i/13-1.3)) for i in range(32)],color="#69cfd4",ancho=8)
        with grupo("nucleo"):
            circulo(-0.6,0,1.36,color=radial("#8c75ce","#47387a"),borde="#c3adff",ancho=5)
            circulo(-0.84,0.19,0.46,color="#e1bef9")
        for j in range(int(cantidad)):
            a=2*pi*j/cantidad+avance*0.8
            with grupo("mitocondria"+str(j)), mueve(3.85*cos(a),2.65*sin(a)), gira(90+a*180/pi):
                elipse(0,0,0.78,0.32,color="#ad5346",borde="#ffbd79",ancho=4)
                camino([(i*0.09-0.54,0.155*sin(i*1.6)) for i in range(13)],color="#ffe1a6",ancho=3)
def dibuja(avance=0.7,cantidad=6,tono="#65e1c5"):
    vista(-6,6,-4.1,4.1)
    celula(0,0,1,avance,cantidad,tono)