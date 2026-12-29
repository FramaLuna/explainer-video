def dibuja(avance=0, giro=0, tono="verde", nombre="Órbita", valores=[3,5,8], entra=1, sale=0):
    vista(-8,8,-4.5,4.5)
    with opacidad(entra*(1-sale)):
        texto(0,3.9,nombre,tam=54,fuente="negrita")
        for i,r in enumerate(valores):
            elipse(0,0,r*0.85,r*0.39,color=None,borde="tenue",ancho=2)
        circulo(0,0,0.62,color="naranja",brillo=16)
        a = radians(avance)
        with grupo("planeta"), mueve(valores[-1]*0.85*cos(a),valores[-1]*0.39*sin(a)):
            circulo(0,0,0.35,color=tono)
            with gira(giro):
                circulo(0.66,0,0.105,color="tinta")
