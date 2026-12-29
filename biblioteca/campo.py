# Campo eléctrico de dos cargas. Centro, semidistancia, cargas izquierda y derecha con signo, densidad de la grilla y avance del trazado.
# muestra: avance 0.7
def campo(x,y,radio,izquierda=1,derecha=-1,densidad=5,avance=1):
    n = int(densidad)
    with mueve(x,y):
        for i in range(-2*n,2*n+1):
            for j in range(-n,n+1):
                u,v = i/n,j/n
                if (abs(u)-1)**2+v*v<0.05:
                    continue
                a,b = 0,0
                for lado,q in [(-1,izquierda),(1,derecha)]:
                    f = q/((u-lado)**2+v*v)**1.5
                    a += (u-lado)*f
                    b += v*f
                m = sqrt(a*a+b*b)
                if m>0.0001:
                    k = 0.39*radio*avance/(n*m)
                    flecha(u*radio-k*a,v*radio-k*b,u*radio+k*a,v*radio+k*b,color=mezcla("#627d9a","#adf4ee",min(1,m*0.45)),ancho=3,punta=10)
        for lado,q in [(-1,izquierda),(1,derecha)]:
            if q!=0:
                c = "#ffa95a" if q>0 else "#64c9ff"
                circulo(lado*radio,0,0.16*radio,color=c)
                texto(lado*radio,0,"+" if q>0 else "−",color="#111928",tam=max(21,mundo(0.25*radio)))

def dibuja(avance=1,izquierda=1,derecha=-1,densidad=5):
    vista(-2.25,2.25,-1.24,1.24)
    campo(0,0,1,izquierda,derecha,densidad,avance)
