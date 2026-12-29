def dibuja(giro=0):
    vista(-9,9,-5,5)
    camara(0,39,20)
    esfera3(0,0,0,0.81,color="#ffac36",emite=0.95)
    lampara3(0,0,0,"#ffe6a0",14)
    for i,color in enumerate(["tenue","naranja","azul","rosa","violeta"]):
        r = 1.6+i*1.15
        orbita = [(r*cos(t*pi/72),r*sin(t*pi/72),0) for t in range(145)]
        for a,b in zip(orbita,orbita[1:]):
            linea3(a[0],a[1],0,b[0],b[1],0,color="#546379",ancho=2)
        ang = radians(giro*3/r+78*i)
        x,y = r*cos(ang), r*sin(ang)
        esfera3(x,y,0,0.17+i*0.046,color=color)
        if i == 2:
            tierra = (x,y)
            esfera3(x+0.51*cos(giro/13),y+0.51*sin(giro/13),0.08,0.092,color="tinta")
    x,y = proyecta3(tierra[0],tierra[1],0)
    lado = 1 if x > 0 else -1
    linea(x+lado*0.32,y,lado*5.84,y,color="azul")
    texto(lado*6.78,y,"Tierra",tam=32)
