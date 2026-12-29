# Plano cartesiano. Avance interpola desde la identidad hasta la matriz [a,b,c,d] por filas. Divisiones por unidad.
# muestra: avance 0.7
def planolineal(x,y,tam,avance=0.7,matriz=[1,0.8,-0.4,1],divisiones=3):
    with mueve(x,y), escala(tam):
        a,b,c,d=matriz
        a,b,c,d=1+avance*(a-1),avance*b,avance*c,1+avance*(d-1)
        n=max(1,int(divisiones))
        for i in range(-n*2,n*2+1):
            t=i/n
            col="#516882" if i!=0 else "#ddeaff"
            w=2 if i!=0 else 4
            linea(a*t-2*b,c*t-2*d,a*t+2*b,c*t+2*d,color=col,ancho=w)
            linea(b*t-2*a,d*t-2*c,b*t+2*a,d*t+2*c,color=col,ancho=w)
        poligono([(0,0),(a,c),(a+b,c+d),(b,d)],color="#ffd065",alfa=0.25)
        flecha(0,0,a,c,color="#63dcff",ancho=8)
        flecha(0,0,b,d,color="#ff83ad",ancho=8)

def dibuja(avance=0.7,matriz=[1,0.8,-0.4,1],divisiones=3):
    vista(-5.4,5.4,-3.1,3.1)
    planolineal(0,0,1,avance,matriz,divisiones)
