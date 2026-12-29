A="#65d5ff"
B="#ff83ad"
C="#ffd065"
D="#43516b"

def punto(x,y,c,r=0.076):
    circulo(x,y,r,color=c,brillo=9)

def dibuja(vuelta=0.1, radio=1, segundo=0, traslado=0, partes=0, rastro=0, medidas=0, guia=0):

    a=2*pi*vuelta
    u,v=cos(a),sin(a)
    x=-1.88*(1-traslado)*segundo
    h=1.88*(1-traslado)+traslado*u
    k=traslado*v
    p,q=h+radio*u,k-radio*v
    zoom=1+0.34*(1-traslado)+0.35*(1-segundo)
    vista(-4.6/zoom,4.6/zoom,-2.48/zoom,2.48/zoom)
    for i in range(-8,9):
        if abs(i/2)<4.1/zoom:
            linea(i/2,-2.18/zoom,i/2,2.18/zoom,color=D,alfa=0.32*tramo(4.1/zoom-abs(i/2),0,0.25),ancho=1.5)
    for i in range(-4,5):
        if abs(i/2)<2.18/zoom:
            linea(-4.1/zoom,i/2,4.1/zoom,i/2,color=D,alfa=0.32*tramo(2.18/zoom-abs(i/2),0,0.25),ancho=1.5)
    linea(-4.1/zoom,0,4.1/zoom,0,color=D,ancho=3)
    if partes*traslado>0:
        with opacidad(partes*traslado):
            for X,Y,c in [(-2.98,v,A),(2.98,-radio*v,B)]:
                linea(X,-1,X,1,color=D,ancho=4)
                for m in [-1,-0.5,0,0.5,1]:
                    linea(X-0.09,m,X+0.09,m,color=D,ancho=3)
                linea(X,0,X,Y,color=c,ancho=10)
                punto(X,Y,c)
                texto(X,1.32,f"{Y:.2f}" if abs(Y)>0.005 else "0.00",tam=43,color=c)
    if guia>0:
        camino([((1+radio)*cos(i*pi/90),(1-radio)*sin(i*pi/90)) for i in range(181)],color=C,ancho=5,alfa=guia)
    if rastro>0:
        camino([((1+radio)*cos(i*pi*rastro/90),(1-radio)*sin(i*pi*rastro/90)) for i in range(181)],color=C,ancho=6)
    for X,Y,R,T,c,f in [(x,0,1,a,A,1),(h,k,radio,-a,B,segundo)]:
        if f>0 and R>0.001:
            with opacidad(f):
                circulo(X,Y,R,relleno=False,borde=c,ancho=4,alfa=0.8)
                linea(X,Y,X+R*cos(T),Y+R*sin(T),color=c,ancho=7)
                punto(X,Y,c,0.049)
                punto(X+R*cos(T),Y+R*sin(T),c)
    if partes>0:
        with opacidad(partes):
            linea(x,0,x+u,0,color=A,ancho=7)
            linea(x+u,0,x+u,v,color=A,ancho=7)
            linea(h,k,p,k,color=B,ancho=7)
            linea(p,k,p,q,color=B,ancho=7)
            if traslado<1:
                linea(x+u,v,h+u,v,color=A,ancho=2,alfa=0.5*(1-traslado))
                linea(x+u,-v,h+u,-v,color=B,ancho=2,alfa=0.5*(1-traslado))
    if traslado>0:
        with opacidad(traslado):
            punto(p,q,C,0.105)
    if medidas>0:
        with opacidad(medidas):
            for X,Y,s,c in [(-3.23,-1.44,"Radio azul",A),(-3.23,-1.95,f"{1:.1f}",A),(3.23,-1.44,"Radio rosa",B),(3.23,-1.95,f"{radio:.1f}",B)]:
                texto(X,Y,s,tam=48,color=c,fuente="negrita")