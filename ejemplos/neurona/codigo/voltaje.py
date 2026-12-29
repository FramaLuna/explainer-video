import membrana
def dibuja(fase=0,umbral=0,estimulo=0):
    vista(-8,8,-4,4)
    oro="#ffbd54"
    azul="#64c9ff"
    def nivel(t):
        return -1.72+0.69*tramo(t,0,1)+3.18*suave(tramo(t,1,2))-4.31*suave(tramo(t,2,3.6))+0.44*suave(tramo(t,3.6,4.5))
    rect(-7.6,-3.1,7.5,3.1,color="#162739")
    texto(-3.85,3.46,"Exterior",tam=38,color="#afc4cd")
    texto(-3.85,-3.53,"Interior",tam=38,color="#afc4cd")
    for i in range(2):
        x=-5.72+i*3.75
        t= fase-1.01-i*0.99
        color=azul if i else oro
        apertura=tramo(t,0,0.23)-tramo(t,0.91+i*0.52,1.08+i*0.66)
        membrana.membrana(x,0,0.75,1,apertura,tramo(t,0.23,0.9+i*0.49),i,color)
        texto(x,2.63,"Potasio" if i else "Sodio",tam=39,color=color)
        for j in range(4):
            circulo(x-1.13+j*0.75,(1-2*i)*(1.23+0.1*sin(tiempo+j)),0.103,color=color,alfa=0.75)
    texto(4.1,3.45,"Voltaje de la membrana",tam=42)
    linea(0.95,-2.91,7.6,-2.91,color="#64768a",ancho=3)
    linea(0.95,-2.91,0.95,2.76,color="#64768a",ancho=3)
    texto(6.78,-3.43,"Tiempo",tam=34,color="#a8bacc")
    texto(0.51,1.97,"+",tam=41,color=oro)
    texto(0.51,-1.72,"−",tam=41,color=azul)
    with opacidad(umbral):
        for j in range(17):
            linea(1+j*0.39,-1.03,1.2+j*0.39,-1.03,color="#ff978b",ancho=3)
        texto(6.92,-0.56,"Umbral",tam=36,color="#ff978b")
    for i in range(90):
        a=i/20
        b=min(fase,a+0.05)
        if b>a:
            linea(1.25+1.36*a,nivel(a),1.25+1.36*b,nivel(b),color=oro if a<2 else azul,ancho=7)
    circulo(1.25+1.36*fase,nivel(fase)+estimulo*0.45,0.136,color=oro if fase<2 else azul,brillo=14)