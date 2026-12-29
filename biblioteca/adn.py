# Doble hélice esquemática. pares indica cuántos peldaños hay, avance gira una vuelta, apertura separa las hebras.
# muestra: avance 0.7
def adn(x=0,y=0,tam=1,pares=25,avance=0.7,apertura=0):
    with mueve(x,y), escala(tam):
        for plano in [-1,0,1]:
            for i in range(int(pares)):
                a=i*2*pi/10.5+avance*2*pi
                u=(i-(pares-1)/2)*0.52
                v=1.72*cos(a)*(1-0.78*apertura)+apertura*2.72
                if plano==0:
                    for s in [-1,1]:
                        color=["#ffbe66","#8b93ee","#fb8197","#89e0b2"][(i*i+i//2+(s+1))%4]
                        linea(u,s*apertura*min(0.68,abs(v)*0.6),u,s*v,color=color,ancho=mundo(0.15))
                else:
                    for s in [-1,1]:
                        if (s*sin(a)>=0) == (plano>0):
                            color="#5ce4d0" if s==1 else "#73a9fa"
                            if plano<0:
                                color=mezcla(color,"#102843",0.42)
                            if i<pares-1:
                                camino([(u+0.052*j,s*(1.72*cos(a+j*2*pi/105)*(1-0.78*apertura)+apertura*2.72)) for j in range(11)],color=color,ancho=mundo(0.23))
                            circulo(u,s*v,0.162,color=color)
def dibuja(pares=25,avance=0.7,apertura=0):
    w=pares*0.26+0.4
    vista(-w,w,-4.1,4.1)
    adn(0,0,1,pares,avance,apertura)