# Neurona sin mielina. avance recorre el axón de 0 a 1, foco amplía su membrana y rotulos nombra las partes.
# muestra: avance 0.7
def neurona(x=0,y=0,tam=1,avance=0.55,foco=0,rotulos=1):
    with mueve(x,y), escala(tam):
        def rama(a,b,d,l,n):
            u,v=a+l*cos(d),b+l*sin(d)
            camino([(a,b),((a+u)/2+0.09*sin(d*8),(b+v)/2+0.08*cos(d*6)),(u,v)],suave=True,color="#71dacf",ancho=2+n*2)
            if n:
                rama(u,v,d+0.42,l*0.69,n-1)
                rama(u,v,d-0.48,l*0.72,n-1)
            else:
                circulo(u,v,0.056,color="#99eee2")
        with grupo("dendritas"):
            for i in range(7):
                rama(-5,0,1.18+i*0.65,1.21,3)
        with grupo("terminales"):
            for i in range(3):
                rama(5.6,0,(i-1)*0.84,1.12,2)
        with grupo("axon"):
            linea(-5,0,5.65,0,color="#89eee0",ancho=mundo(0.38))
            linea(-5,0,5.65,0,color="#174851",ancho=mundo(0.28))
        with grupo("soma"):
            poligono([(-5,1),(-3.9,0.34),(-2.9,0.16),(-2.9,-0.16),(-3.9,-0.34),(-5,-1)],color="#357f81")
            circulo(-5,0,1.1,color=radial("#68d4bd","#286273"),borde="#92e9db",ancho=4)
            circulo(-5.15,0,0.58,color="#213355",borde="#90aedc",ancho=3)
            circulo(-5.25,0.13,0.19,color="#829eda")
        p=-3.7+9.3*avance
        with grupo("impulso"):
            for i in range(12):
                circulo(p-i*0.09,0,0.23-i*0.012,color="#ffbc54",alfa=(1-i/12)**2)
            circulo(p,0,0.19,color="#fff3ab",brillo=22)
        with opacidad(rotulos):
            texto(-5,-3.65,"Dendritas",tam=39,color="#92e9db")
            texto(6.55,-3,"Terminales",tam=39,color="#92e9db")
            texto(0.6,1.35,"Axón",tam=44,color="#92e9db")
            linea(0.6,0.97,0.6,0.31,color="#92e9db",ancho=3)
        if foco>0:
            with opacidad(foco):
                circulo(0.95,0,0.65+0.7*foco,relleno=False,borde="#ffce72",ancho=4)
                texto(0.95,-2,"Membrana",tam=40,color="#ffce72")

def dibuja(avance=0.55,foco=0,rotulos=1):
    vista(-9,9,-4.2,4.2)
    neurona(0,0,1,avance,foco,rotulos)