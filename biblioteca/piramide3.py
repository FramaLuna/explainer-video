# Cámara y pirámide de visión. avance desplaza el plano de imagen, abertura es el ángulo vertical en grados y giro el punto de vista exterior.
# muestra: avance 0.7
def piramide3(x,y,z,tam,avance=0.7,abertura=40):
    with mueve3(x,y,z), escala3(tam):
        caja3(0,-5.3,0,2,1.5,1.45,color="#506480")
        caja3(0,-5.25,0.89,0.94,0.77,0.38,color="#8799b1")
        tubo3([(0,-4.7,0),(0,-4,0)],0.58,color="#253b55")
        tubo3([(0,-4.14,0),(0,-3.99,0)],0.49,color="#48cfeb",emite=0.4)
        for d in [8,1+6*avance]:
            h=d*tan(radians(abertura/2))
            w=h*1.55
            puntos=[(u*w,d-4,v*h) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
            c="#47d4ee" if d==8 else "#ffae54"
            for i in range(4):
                tubo3([puntos[i],puntos[(i+1)%4]],0.045,color=c,emite=0.6)
                if d==8:
                    tubo3([(0,-4,0),puntos[i]],0.024,color="#90b3ce")
            if d<8:
                for k in [-0.33,0.33]:
                    tubo3([(k*w,d-4,-h),(k*w,d-4,h)],0.018,color=c)
                    tubo3([(-w,d-4,k*h),(w,d-4,k*h)],0.018,color=c)

def dibuja(avance=0.7,abertura=40,giro=62):
    camara(giro,24,23,(0,0,0),29)
    piramide3(0,0,0,1,avance,abertura)