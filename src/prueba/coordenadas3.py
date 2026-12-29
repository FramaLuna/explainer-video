def dibuja(t=1):
    camara(29,28,13,mira=(0,0,0.6))
    ejes3(3)
    superficie3(lambda x,y:0.09*(x*x-y*y),-2,2,-2,2,n=36,rejilla=True)
    curva3(lambda a:(cos(a),sin(a),0.5+a/7),0,4*pi,trazo=t,color="rosa",ancho=6)
    vector3(1.8,0.6,2.7,trazo=t,color="naranja")
    flecha3(-2,-1,1,-2,-1,2.5,color="verde",trazo=t)
