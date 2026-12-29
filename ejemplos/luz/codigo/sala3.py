import cuarto
ANCHO, ALTO, pared, caminos = cuarto.ANCHO, cuarto.ALTO, cuarto.pared, cuarto.caminos

def dibuja(avance=0, giro=0, corta=0):
    camara(28 + giro, 22, 40, mira=(12, 6, 6), abertura=36)
    caja3(12, 6, -0.25, 24, 12, 0.5, color="#4b5670")
    caja3(12, 12.2, 7, 24, 0.4, 14, color="#59657f")
    with grupo("ventana"):
        for y, l in [(1.5, 3), (10.5, 3)]:
            caja3(0, y, 7, 0.4, l, 14, color="#66718c")
        caja3(0, 6, 3.5, 0.4, 6, 7, color="#66718c")
        caja3(0, 6, 13, 0.4, 6, 2, color="#66718c")
        caja3(-0.12, 6, 9.5, 0.14, 6, 5, color="#ffca75", emite=0.48)
        for y in (3, 6, 9):
            caja3(0.21, y, 9.5, 0.22, 0.18, 5.1, color="#32445e")
    for x in (7.5, 16.5):
        caja3(x, 6, 3.5, 5, 8, 0.5, color="#a5683a")
        for dx in (-2.2, 2.2):
            caja3(x + dx, 6, 1.6, 0.5, 7, 3.2, color="#74482a")
    celdas = []
    for x in range(1, 23):
        prende = tramo(avance, x, x + 1)
        if prende <= 0:
            continue
        for y in range(3, 9):
            solo = 1 if y == 5 else 1 - corta
            for z in range(1, 13):
                v = caminos[0][z][x] * prende * solo
                if v > 0.04 and not pared[z][x]:
                    celdas.append((x + 0.5, y + 0.5, z + 0.5, rampa(v, ["#ec6910", "#ffb32f", "#ffec99"]), 0.115 * v + corta * 0.6 * v))
    cubos3(celdas, lado=0.74, emite=0.7)
