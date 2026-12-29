# Curva de Koch. Nivel es el número de subdivisiones (1 a 6), avance eleva los picos del último paso.
# muestra: avance 0.7
def koch(x,y,tam,avance=0.7,nivel=4):
    with mueve(x,y), escala(tam):
        pts=[(-3.5,-1),(3.5,-1)]
        n=max(1,min(6,int(nivel)))
        for k in range(n):
            nuevos=[pts[0]]
            for i in range(len(pts)-1):
                a,b=pts[i]
                c,d=pts[i+1]
                u,v=(c-a)/3,(d-b)/3
                h=sqrt(3)/2*(avance if k==n-1 else 1)
                for punto in [(a+u,b+v),(a+1.5*u-h*v,b+1.5*v+h*u),(a+2*u,b+2*v),(c,d)]:
                    nuevos.append(punto)
            pts=nuevos
        linea(-3.5,-1,3.5,-1,color="#424f69",ancho=3)
        for i in range(4):
            m=(len(pts)-1)//4
            camino(pts[i*m:(i+1)*m+1],color=rampa(i/3,["#54ddff","#ad96ff","#ff86a8"]),ancho=4)
        for u in [-3.5,3.5]:
            circulo(u,-1,0.068,color="#ffd065")

def dibuja(avance=0.7,nivel=4):
    vista(-4,4,-2.3,2.3)
    koch(0,0,1,avance,nivel)
