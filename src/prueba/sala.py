"""La luz avanza una columna a la vez."""
N = 24
luz = [[0] * N for i in range(14)]
for y in range(5, 11):
    luz[y][0] = 1
for x in range(1, N):
    for y in range(14):
        luz[y][x] = (luz[y][x-1] + luz[min(y+1, 13)][x-1]) / 2

def dibuja(avance=0, giro=0):
    vista(0, 24, 0, 14)
    mapa(0, 0, 24, 14, luz, colores=["noche", "naranja", "#ffe9b0"], hasta=avance)
    rect(0, 0, 0.5, 14, color="tenue")
    with grupo("baldosa"):
        rect(12, 0, 1, 0.4, color="verde")
    with mueve(18, 10), gira(giro):
        flecha(0, 0, 3, 0, color="naranja", ancho=6, brillo=12)
    texto(max(1.8,min(avance,22.2)), 13, "capa " + str(int(avance)), tam=34)
