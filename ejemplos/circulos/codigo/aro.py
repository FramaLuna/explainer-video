def dibuja(angulo=0, altura=55):
    camara(-90, altura, 18, mira=(0,0,0), abertura=27)
    toro3(0,0,0,3.3,0.045,color="#61cffa")
    a=radians(angulo)
    x,y=3.3*cos(a),3.3*sin(a)
    tubo3([(0,0,0),(x,y,0)],0.035,color="#61cffa")
    esfera3(0,0,0,0.09,color="tinta")
    esfera3(x,y,0,0.17,color="#ffbb4d",emite=0.6)