def dibuja(avance=0.5):
    camara(28,53,15,(0,0,0.55))
    def f(x,y):
        return 0.105*(x*x+y*y)+0.29*sin(2*x+avance*2)*cos(y)
    superficie3(f,-3,3,-3,3,colores=["azul","verde","naranja"],n=60)
    x = 2.8*(1-avance)
    y = -x
    z = f(x,y)+0.18
    with grupo("bola"):
        esfera3(x,y,z,0.2,color="rosa",emite=0.6)
    texto3(x,y,z+0.84,"z = "+str(int(z*100)/100),tam=36)
