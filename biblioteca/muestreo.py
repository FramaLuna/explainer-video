# Onda continua y muestras discretas. avance recorre el intervalo, cantidad fija los puntos y ciclos la frecuencia visible.
# muestra: avance 0.7
def muestreo(x,y,tam,avance=0.75,cantidad=16,ciclos=2.5):
    with mueve(x,y), escala(tam):
        for i in range(-3,4):
            linea(-7,i,7,i,color="#435267" if i==0 else "#242d3d",ancho=3)
        for i in range(200):
            u=i/200
            v=(i+1)/200
            linea(-7+14*u,2.7*sin(2*pi*ciclos*u),-7+14*v,2.7*sin(2*pi*ciclos*v),color="#47d4ee",ancho=5)
        n=max(1,int(cantidad))
        for i in range(n+1):
            u=i/n
            if u<=avance:
                h=2.7*sin(2*pi*ciclos*u)
                p=-7+14*u
                linea(p,0,p,h,color="#ff9947",ancho=5)
                circulo(p,h,0.125,color="#ffb666",brillo=12)
        linea(-7+14*avance,-3.4,-7+14*avance,3.4,color="tinta",ancho=3)

def dibuja(avance=0.75,cantidad=16,ciclos=2.5):
    vista(-8,8,-4,4)
    muestreo(0,0,1,avance,cantidad,ciclos)