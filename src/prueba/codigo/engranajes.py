def rueda(r, n, a, tono):
    with gira(a):
        for k in range(n):
            with gira(360*k/n):
                rect(-0.15,r-0.1,0.3,0.34,color=tono)
        circulo(0,0,r,color=tono)
        circulo(0,0,r*0.7,color="noche")
        rect(-r*0.08,-r*0.8,r*0.16,r*1.6,color=tono)
        circulo(0,0,r*0.17,color="tinta")

def dibuja(giro=0):
    vista(-3,3,-1.8,1.8)
    with mueve(-1,0): rueda(1.4,18,giro,"naranja")
    with mueve(1.35,0): rueda(0.75,10,18-giro*1.8,"azul")
