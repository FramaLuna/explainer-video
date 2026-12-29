def dibuja(titulo="Ondas", puntos=[0, 1, 2], tono="verde"):
    vista(-6, 6, -3, 3)
    a = tramo(tiempo, 0, 3)
    c = mezcla(rgb(88, 170, 255), tono, a)
    texto(0, 2.55, f"{titulo}   {tiempo:.1f} s", tam=52, fuente="negrita")
    linea(-5, 0, 5, 0, color="tenue", ancho=2)
    curva(lambda x: sin(x + tiempo), -5, 5, color=c, ancho=7)
    for i in range(11):
        x = i - 5
        with grupo(f"punto{i}"), mueve(x, sin(x + tiempo)), escala(0.8 + 0.3 * vaiven(tiempo + i/11)):
            circulo(0, 0, 0.1, color=rampa(i/10, ["azul", "verde", "naranja"]))
    with mueve(entre(-4, 4, a), -2), gira(tiempo*80), opacidad(0.85):
        poligono([(0, 0.4), (-0.4, -0.3), (0.4, -0.3)], color="naranja")
    for x in puntos:
        rect(x, -2.8, 0.3, 0.04 + ruido(x, tiempo)*0.3, color=tono)
