# Círculos de Fourier. Avance en vueltas, radios, frecuencias con signo y fases iniciales en grados, en el mismo orden.
# muestra: avance 0.7
def epiciclos(x,y,tam,avance=0.7,radios=[1.45,0.325,0.325],frecuencias=[1,-4,6],fases=[0,0,0]):
    with mueve(x,y), escala(tam):
        n=min(len(radios),min(len(frecuencias),len(fases)))
        traza=[]
        for i in range(321):
            u,v=0,0
            for j in range(n):
                a=2*pi*avance*i/320*frecuencias[j]+radians(fases[j])
                r=radios[j]
                p,q=u+r*cos(a),v+r*sin(a)
                if i==320:
                    c=rampa(j/max(1,n-1),["#62daff","#bc9bff","#ff83ad"])
                    circulo(u,v,r,relleno=False,borde=c,ancho=3,alfa=0.7)
                    linea(u,v,p,q,color=c,ancho=5)
                    circulo(u,v,0.046,color=c)
                u,v=p,q
            traza.append((u,v))
        camino(traza,color="#ffd065",ancho=5)
        circulo(u,v,0.09,color="#ffd065",brillo=12)

def dibuja(avance=0.7,radios=[1.45,0.325,0.325],frecuencias=[1,-4,6],fases=[0,0,0]):
    vista(-4.5,4.5,-2.6,2.6)
    epiciclos(0,0,1,avance,radios,frecuencias,fases)
