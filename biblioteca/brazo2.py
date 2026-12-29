# Brazo articulado de dos eslabones. avance recorre el arco, hombro y codo ajustan ángulos en grados y pinza regula la apertura.
# muestra: avance 0.7
def brazo2(x,y,tam,avance=0.7,hombro=68,codo=-94,pinza=0.5):
    with mueve(x,y), escala(tam):
        a=radians(hombro-40*avance)
        b=a+radians(codo+46*avance)
        u=4.8*cos(a)
        v=4.8*sin(a)
        p=u+4.3*cos(b)
        q=v+4.3*sin(b)
        rect(-1.65,-1.05,3.3,0.48,color="#526582",radio=0.12)
        poligono([(-1.2,-0.6),(1.2,-0.6),(0.55,0.25),(-0.55,0.25)],color="#91a6be")
        for l,m,r,s in [(0,0,u,v),(u,v,p,q)]:
            linea(l,m,r,s,color="#36445c",ancho=mundo(1.04))
            linea(l,m,r,s,color="#ff9947",ancho=mundo(0.76))
            linea(l,m,r,s,color="#ffcd88",ancho=mundo(0.085))
        for i in [-1,1]:
            k=p+i*(0.25+pinza*0.5)
            linea(p,q,k,q-0.63,color="#91a6be",ancho=mundo(0.21))
            linea(k,q-0.63,k,q-1.21,color="#47d4ee",ancho=mundo(0.18))
        for l,m in [(0,0),(u,v),(p,q)]:
            circulo(l,m,0.65,color="#91a6be")
            circulo(l,m,0.49,color="#243049")
            circulo(l,m,0.18,color="#47d4ee")

def dibuja(avance=0.7,hombro=68,codo=-94,pinza=0.5):
    vista(-3,11,-3.5,5.8)
    brazo2(0,0,1,avance,hombro,codo,pinza)