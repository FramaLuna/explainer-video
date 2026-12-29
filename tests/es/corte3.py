def dibuja(t=0):
    camara(36*t,28*t,11,abertura=35*t,fondo="cielo")
    with corta3("z",0.95-t*1.2,color="#ffc665"):
        esfera3(-1.5,0,0,1.38,color="azul")
    with corta3("x",1.5+t*0.3,color="#f88a00"):
        cilindro3(1.5,0,0,1.15,2.6,material="metal")
    texto3(0,0,-3.25,"Sección",fuente="mono",tam=44,color="noche")
