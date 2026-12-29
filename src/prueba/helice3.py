def punto(i,lado,abre):
    t = i*pi/6
    k = tramo(abre*34,i,i+7)
    return ((i-13.5)*0.42,lado*cos(t)*(1-k),lado*(sin(t)*(1-k)+k*1.85))

def dibuja(abre=0.4):
    camara(10,17,15)
    for lado,color in [(-1,"azul"),(1,"verde")]:
        camino = [punto(i/3,lado,abre) for i in range(82)]
        tubo3(camino,0.105,color=color)
        for i in range(28):
            x,y,z = punto(i,lado,abre)
            k = tramo(abre*34,i,i+7)
            esfera3(x,y,z,0.145,color=color)
            tubo3([(x,y,z),(x,k*y,k*z*0.59)],0.07,color="naranja" if (i+lado)%3 == 0 else "tinta")
