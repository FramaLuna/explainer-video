# Bicapa con canales. cantidad de poros, apertura y avance de 0 a 1, salida invierte el flujo, tono colorea los iones.
# muestra: avance 0.4
def membrana(x=0,y=0,tam=1,cantidad=3,apertura=1,avance=0.4,salida=0,tono="#ffbe55"):
    with mueve(x,y), escala(tam):
        for i in range(int(cantidad)):
            with mueve(5*(i-(cantidad-1)/2),0):
                with grupo("lipidos"+str(i)):
                    for j in range(4):
                        for lado in [-1,1]:
                            a=lado*(1.12+j*0.39)
                            for s in [-1,1]:
                                for k in [-1,1]:
                                    linea(a+0.08*k,s*0.68,a+0.11*k,s*0.06,color="#488a98",ancho=4)
                                circulo(a,s*0.78,0.179,color=radial("#adf8db","#429f9f"))
                with grupo("canal"+str(i)):
                    for lado in [-1,1]:
                        u=lado*(0.245+0.33*apertura)
                        camino([(0.7*lado,-1.03),(u,-0.35),(u,0.35),(0.7*lado,1.03)],suave=True,ancho=mundo(0.53),color="#9384d9")
                        for s in [-1,1]:
                            circulo(0.7*lado,1.03*s,0.268,color="#b2a5ff")
                with grupo("ion"+str(i)):
                    h=(1-2*salida)*(2.45-4.9*avance)
                    circulo(0,h,0.246,color=tono)
                    for d in [0,1]:
                        linea(-0.13*d,h-0.13*(1-d),0.13*d,h+0.13*(1-d),ancho=3,color="#162036")
def dibuja(cantidad=3,apertura=1,avance=0.4,salida=0,tono="#ffbe55"):
    a=2.5*cantidad+0.3
    vista(-a,a,-3.2,3.2)
    membrana(0,0,1,cantidad,apertura,avance,salida,tono)