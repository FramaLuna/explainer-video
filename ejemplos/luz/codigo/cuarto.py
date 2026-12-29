# El cuarto en un corte: 24 x 14 celdas. pared[y][x], con y para arriba.
ANCHO, ALTO = 24, 14
pared = [[x in (0, 23) or y in (0, 13) for x in range(ANCHO)] for y in range(ALTO)]
for y in range(7, 12):
    pared[y][0] = False                 # la ventana
for y in range(8, 13):
    pared[y][16] = True                 # la viga
for x0 in (5, 14):                      # dos bancos
    for x in range(x0, x0 + 5):
        pared[3][x] = True
    for y in (1, 2):
        pared[y][x0] = True
        pared[y][x0 + 4] = True

def barre(sentido, corre, vertical=False):
    """Cada celda toma mitad de la de atras y mitad de la de atras corrida."""
    n, m = (ALTO, ANCHO) if vertical else (ANCHO, ALTO)
    llega = [[0] * ANCHO for y in range(ALTO)]
    sale = [[0] * ANCHO for y in range(ALTO)]
    for paso in range(n):
        i = paso if sentido > 0 else n - 1 - paso
        for j in range(m):
            suma = 0
            for k in (j, j - corre):
                if paso == 0:
                    suma += 0.5 if (not vertical and sentido > 0) else 0
                elif 0 <= k < m:
                    suma += 0.5 * (sale[i - sentido][k] if vertical else sale[k][i - sentido])
            y, x = (i, j) if vertical else (j, i)
            llega[y][x] = suma
            sale[y][x] = 0 if pared[y][x] else suma
    return llega

caminos = [barre(1, -1), barre(1, 1), barre(-1, 1), barre(-1, -1),
           barre(1, 1, True), barre(1, -1, True), barre(-1, 1, True), barre(-1, -1, True)]
