from math import sin, cos, pi

def dibuja(largo=3, tono="naranja"):
    vista(-4,4,-4,0.8)
    a = pi/4 * sin(2*tiempo)
    x,y = largo*sin(a),-largo*cos(a)
    rect(-3,0,6,0.1,color="tenue")
    linea(0,0,x,y,ancho=5)
    with grupo("masa"):
        circulo(x,y,0.35,color=tono)
        circulo(x-0.1,y+0.1,0.065,color="tinta")
