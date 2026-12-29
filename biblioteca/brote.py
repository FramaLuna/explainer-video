# Planta en germinación. avance de 0 a 1 desarrolla raíz, tallo y hojas, pares determina los nudos y tono pinta las hojas.
# muestra: avance 0.92
def brote(x=0,y=0,tam=1,avance=0.92,pares=4,tono="#7dda9e"):
    with mueve(x,y), escala(tam):
        linea(-3.3,0,3.3,0,color="#be8763",ancho=5)
        with grupo("raiz"):
            for j in range(9):
                a=(j-4)*0.31
                largo=(2.3-abs(a)*0.45)*tramo(avance,abs(a)*0.25,0.89)
                camino([(0,0),(0.18*sin(a),-0.36*largo),(largo*sin(a),-largo*cos(0.8*a))],suave=True,color="#ebc490",ancho=6-abs(j-4)*0.8)
        with grupo("semilla"):
            elipse(0,-0.1,0.4,0.23,color="#bc7953",borde="#edc494",ancho=3)
        h=4.65*tramo(avance,0.12,1)
        linea(0,0,0,h,color="#a1e1a2",ancho=10)
        for i in range(int(pares)):
            y0=0.55+3.3*i/pares
            k=tramo(h,y0,y0+1.12)*(1-0.48*i/pares)
            if k>0:
                for s in [-1,1]:
                    with grupo("hoja"+str(2*i+(s+1)//2)), mueve(0,y0), escala(k), gira(s*(54-28*k)):
                        poligono([(s*2.36*j/24,0.53*sin(j*pi/24)) for j in range(25)]+[(s*2.36*j/24,-0.44*sin(j*pi/24)) for j in range(24,-1,-1)],color=mezcla(tono,"#236956",0.36 if s<0 else 0))
                        linea(0,0,s*2.27,0,color="#d1f4b1",ancho=3)
                        for j in range(1,5):
                            linea(s*0.38*j,0,s*(0.38*j+0.29),0.32*sin(j*0.6),color="#c5eda9",ancho=2)
def dibuja(avance=0.92,pares=4,tono="#7dda9e"):
    vista(-4,4,-2.7,5.35)
    brote(0,0,1,avance,pares,tono)