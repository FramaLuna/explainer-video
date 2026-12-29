def dibuja(giro=42):
    camara(21,12,14,(0,0,1.68))
    a = radians(giro)
    x = sin(a)
    z = cos(a)
    altura = z+sqrt(9-x*x)
    with gira3(90,"x"):
        cilindro3(0,0,0,0.38,3,color="tenue")
        for y in [-0.54,0.54]:
            cilindro3(0,0,y,1.19,0.22,color="#3a5269")
        cilindro3(x,z,0,0.24,1.65,color="naranja")
    with grupo("biela"):
        tubo3([(x,0,z),(0,0,altura)],0.18,color="naranja")
        with gira3(90,"x"):
            cilindro3(x,z,0,0.33,0.75,color="naranja")
            cilindro3(0,altura,0,0.29,1.7,color="naranja")
    with mueve3(0,0,altura):
        cilindro3(0,0,0,0.92,0.94,color="verde")
        for h in [0.13,0.32]:
            toro3(0,0,h,0.925,0.047,color="tinta")
    cilindro3(0,0,3.1,1.03,3.65,alfa=0.14,color="azul")
    flecha3(1.65,0,2.1,1.65,0,altura+0.45,color="verde",ancho=8)
