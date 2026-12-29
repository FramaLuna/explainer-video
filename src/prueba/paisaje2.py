def dibuja(t=0):
    vista(0,16,0,9)
    cielo=mezcla("#398cff","#121734",t)
    horizonte=mezcla("#ffda96","#473565",t)
    rect(0,0,16,9,color=degrade(horizonte,cielo,90))
    estrellas=[(i*2.37%16,4.6+i*1.93%4.3) for i in range(65)]
    with opacidad(t):
        puntos(estrellas,.022,color="blanco")
    with difumina(26):
        circulo(4+8*t,6.7-4.9*t,1.24,color="#ffd27e",alfa=.55)
    circulo(4+8*t,6.7-4.9*t,.85,color="#fff1b4",brillo=36)
    with opacidad(t):
        svg("M0 .65 A.65 .65 0 1 1 -.6 -.25 A.55 .55 0 0 0 0 .65Z",3,6.8,color="tinta")
    for k in range(3):
        cresta=[(i/5,3.6-k*.93+.5*sin(i*.15+2*k)+.38*cos(i*.29)) for i in range(81)]
        poligono([(0,0)]+cresta+[(16,0)],color=["#474370","#282a50","#11182a"][k])
    texto(14.9,7.75,"Atardecer",alinea="derecha",tam=56,fuente="negrita")
