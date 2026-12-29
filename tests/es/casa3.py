def dibuja(avance=1):
    camara(30,23,16,(0,0,1.64))
    plano3(0,0,0,8,6,color="#386362")
    with escala3(1,1,max(0.001,tramo(avance,0,0.42))):
        caja3(0,0,1.25,5,4,2.5,color="#f2e1bd")
        for x in [-1.52,1.52]:
            caja3(x,-2.04,1.48,1.02,0.1,1.02,color="azul")
            caja3(x,-2.13,1.48,0.07,0.12,1.02,color="tinta")
        caja3(0,-2.08,1,1.02,0.18,2,color="#794e45")
    with grupo("techo"), mueve3(0,0,2.5+1.6*(1-tramo(avance,0.42,0.8))):
        malla3([(-2.9,-2.3,0),(2.9,-2.3,0),(0,-2.3,1.5),(-2.9,2.3,0),(2.9,2.3,0),(0,2.3,1.5)],[(0,1,2),(3,4,5),(0,2,5,3),(1,4,5,2)],color="#e46d44",alfa=tramo(avance,0.42,0.57))
    k = max(0.001,tramo(avance,0.7,1))
    with mueve3(3.3,0.75,0), escala3(k):
        cilindro3(0,0,0.6,0.15,1.2,color="#965c41")
        cono3(0,0,1.75,0.8,2.3,color="verde")
