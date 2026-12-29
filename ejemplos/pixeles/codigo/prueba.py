import raster

def dibuja(avance=0,inverso=0):
    vista(-10,10,-5,5)
    a=tramo(avance,0,1)
    b=tramo(avance,2,3)
    if inverso>0:
        a,b=b,a
    raster.raster(-3.7,0,0.79,a,b,0,0,1,inverso,1)
    for j in range(2):
        c="#47d4ee" if j==1 else "#ff9947"
        h=3.45-1.5*j
        t=min(1,(b if j==1 else a)*3.5)
        texto(4,h,"2" if j==1 else "7",tam=53,color=c)
        linea(4.6,h,9,h,color="#273246",ancho=12)
        linea(4.6,h,4.6+(1 if j==1 else 3.5)*t,h,color=c,ancho=12)
        circulo(4.6+(1 if j==1 else 3.5)*t,h,0.14,color=c)
    linea(2.95,0.85,9.5,0.85,color="#475568",ancho=3)
    mensaje='Píxel marcado'
    if avance>2.28:
        mensaje='7 > 2    ·    se conserva' if inverso>0 else '2 < 7    ·    se reemplaza'
    texto(6.2,0.12,mensaje,tam=41)
    c="#202835"
    s="—"
    if a>0.65:
        c="#ff9947"
        s="7"
    if b>0.35:
        c="#47d4ee"
        s="2"
    rect(3.45,-3.4,2.5,2.5,color=c,radio=0.14)
    texto(7.8,-2.15,s,tam=120,color=c)
    texto(4.7,-4,"color",tam=38,color="tenue")
    texto(7.8,-4,"profundidad",tam=38,color="tenue")