import engranaje
oro = "#ffad55"
agua = "#59dce6"
lila = "#bb98ff"

def rotulo(x,y,s,c):
    texto(x,y,s,color=c,tam=42,fuente="negrita")

def barrido(x,r,angulo,c):
    pts = []
    for i in range(81):
        a = radians(90+angulo*i/80)
        pts.append((x+r*cos(a),r*sin(a)))
    if abs(angulo)>0.5:
        camino(pts,color=c,ancho=7)

def dibuja(vuelta=0,separa=0,puente=0,rastro=0,cuenta=0,detalle=0,palanca=0,final=0,puerta=0,radio=0):
    k = 1+detalle*0.90
    vista(-10.8/k,10.8/k,-5.65/k,5.65/k)
    x = -4-2*separa+detalle*2
    y = 2+2*separa+detalle*2
    for i in range(-10,11):
        for j in range(-5,6):
            circulo(i,j,0.018,color="#354359")
    a = 360*vuelta
    b = -7.5*(1-puente)+180*vuelta*(2*puente-1)
    if puerta>0:
        with opacidad(puerta):
            t = radians(12+38*radio)
            linea(-5,-2,5,-2,color="#425367",ancho=6,raya=16)
            linea(-5,-2,10*cos(t)-5,10*sin(t)-2,color=oro,ancho=35)
            circulo(-5,-2,0.39,color="#26334a",borde="tinta",ancho=5)
            rotulo(-5,-3,"Bisagra","tinta")
            u,v = -5+(2+7*radio)*cos(t),-2+(2+7*radio)*sin(t)
            flecha(u+2*sin(t),v-2*cos(t),u,v,color=agua,ancho=10)
            circulo(u,v,0.16,color="tinta")
        if puerta>=1:
            return
    with grupo("entrada"), opacidad(1-puerta):
        engranaje.rueda(x,0,2,12,a,oro)
    with grupo("salida"), opacidad(1-puerta):
        engranaje.rueda(y,0,4,24,b,agua,1,7.5*(1-puente))
    if puente>0:
        with opacidad(puente):
            engranaje.rueda(-2,7*(1-puente),2,12,-15-a,lila)
    if detalle>0:
        with opacidad(detalle):
            circulo(0,0,0.67,relleno=False,borde="tinta",ancho=3)
            linea(0,0.68,0,1.65,color="tinta",ancho=3)
            texto(0,1.99,"Contacto",tam=43)
    if rastro>0:
        with opacidad(rastro):
            barrido(x,1.24,min(360,a),oro)
            barrido(y,2.48,(b+7.5*(1-puente)),agua)
    if cuenta>0:
        with opacidad(cuenta):
            rotulo(x,-3.45,"12 dientes",oro)
            rotulo(y,-5.07,"24 dientes",agua)
            if puente>0.99:
                rotulo(-2,3.15,"12 dientes",lila)
    if final>0:
        with opacidad(final):
            rotulo(x,3.36,"1 vuelta",oro)
            rotulo(y,5.09,"½ vuelta",agua)
    if palanca>0:
        with opacidad(palanca):
            for centro,r,c in [(x,2,oro),(y,4,agua)]:
                linea(centro,0,-2,0,color=c,ancho=8)
                circulo(centro,0,0.13,color="tinta")
                rect((centro-2)/2-0.78,-1.06,1.56,0.78,color="#10111b",radio=0.18)
                rotulo((centro-2)/2,-0.67,f"{r} cm",c)
            flecha(-2.1,0,-2.1,-2.1,color=oro,ancho=7)
            flecha(-1.9,0,-1.9,2.1,color=agua,ancho=7)
            rotulo(-4,3.5,"Fuerzas opuestas", "tinta")
