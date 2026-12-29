import cuarto
ANCHO, ALTO, pared, caminos = cuarto.ANCHO, cuarto.ALTO, cuarto.pared, cuarto.caminos

def dibuja(avance=0, camino=0, junta=0, celda=0, entra=1):
    vista(-1.5, 24.5, -0.8, 15)
    a, b = int(camino), min(int(camino) + 1, 1)
    u = camino - a
    with grupo("cuarto"):
        for y in range(ALTO):
            for x in range(ANCHO):
                if pared[y][x]:
                    rect(x, y, 1, 1, color="#6b554b", borde="#121116", ancho=2, alfa=entra)
                    continue
                v = entre(caminos[a][y][x], caminos[b][y][x], u) * (1 - junta)
                v += junta * min(1, sum([c[y][x] for c in caminos]) / 3)
                prende = tramo(avance, x, x + 1)
                rect(x + 0.03, y + 0.03, 0.94, 0.94, color=rampa(v * prende, ["#1b1a22", "#8a4a08", "naranja", "#ffe9b0"]), alfa=entra)
    for i in range(5):                                   # el sol en la ventana
        f = (tiempo * 0.7 + i * 0.37) % 1
        baja = entre(-0.5, 0.5, camino)
        flecha(-1.4 + f * 0.5, 7.5 + i - baja * 0.5, -0.5 + f * 0.5, 7.5 + i, color="#ffcb70", ancho=4, alfa=entra * vaiven(f))
    if 0 < avance < ANCHO:
        linea(avance, 0, avance, ALTO, color="verde", ancho=5, brillo=16)
        texto(avance, 14.5, f"columna {int(avance) + 1}", tam=34, color="verde")
    x, y = 4, 6                                          # de donde saca la luz una celda
    if True:
        with grupo("vecinas"), opacidad(celda):
            rect(x, y, 1, 1, relleno=False, borde="tinta", ancho=6)
            for k in (0, 1):
                rect(x - 1, y + k, 1, 1, relleno=False, borde="verde", ancho=5)
                flecha(x - 0.5, y + k + 0.5, x + 0.3, y + 0.5, color="verde", ancho=6)
                texto(x - 0.5, y + k + 0.78, "½", tam=26, color="verde", fuente="negrita")
