def dibuja(t=0):
    vista(0,16,0,9)
    texto(8,8,"Corriente continua",tam=57,fuente="negrita")
    ruta = [(2,4.8),(2,6.5),(14,6.5),(14,2),(2,2),(2,4)]
    camino(ruta,color="#4a627c",ancho=12)
    camino(ruta,color="#68ddf3",ancho=7,trazo=t,brillo=12)
    for i in range(14):
        x = 2+12*((i/14+t*.4)%1)
        circulo(x,6.5,.065,color="tinta",brillo=9,alfa=.3+.7*t)
        circulo(16-x,2,.065,color="tinta",brillo=9,alfa=.3+.7*t)
    linea(1.45,4.8,2.55,4.8,ancho=9)
    linea(1.72,4,2.28,4,ancho=9)
    texto(1.1,5.25,"+",tam=50,color="naranja")
    texto(1.1,3.6,"−",tam=50,color="azul")
    with mueve(14,4.25):
        circulo(0,0,.94,color=radial("#fff6aa","#ee8e32") if t>=.5 else "#403c36",borde="#ffd585",brillo=35*t)
        linea(-.54,-.54,.54,.54,color="noche",ancho=6)
        linea(.54,-.54,-.54,.54,color="noche",ancho=6)
    formula(8,4.35,"I = \\frac{V}{R}",tam=98)
    formula(8,.85,"V = 12\\,\\mathrm{V}",tam=48,color="tinta")
