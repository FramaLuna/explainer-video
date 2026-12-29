import math
import apoyo_py
import random
"""Datos compartidos y pruebas de semántica."""
N = 6
tabla = [[0] * N for i in range(4)]
for i in range(4):
    tabla[i][2] += i
def inicia():
    global total
    total = sum(range(1, 5))
inicia()
datos = lee("datos_py.csv")

def adentro(x, y=1):
    with con(), con():
        return x + y

def dibuja():
    a, b = 1, 2
    a, b = b, a
    d = {"x": 2}
    d["x"] += 1
    l = [x*x for x in range(6) if x % 2 == 0]
    l.append(1)
    r = 0
    for i, x in enumerate(l):
        r += x
    if l[::-1] != [1, 16, 4, 0] or l[1:3] != [4, 16]:
        return -1
    elif (l[-1], len(l)) != (1, 4):
        return -2
    else:
        r += 0
    for clave, valor in d.items():
        if clave != "x" or valor != 3 or d.get("z", 9) != 9: return -3
    j = 0
    while True:
        with con():
            j += 1
            if j < 3: continue
            break
    if j != 3 or total != 10 or math.sin(0) != 0: return -4
    if datos[1][0] != "Buenos, Aires" or datos[1][1] != 5: return -5
    if f"r={r:.1f}" != "r=21.0": return -6
    if apoyo_py.doble(4) != 8 or apoyo_py.K != 2: return -7
    if (1 if False else 2) != 2 or (3 if True else 1/0) != 3: return -8
    if not (True or 1/0) or (False and 1/0): return -9
    if [x+y for x,y in zip([1,2],[3,4])] != [4,6]: return -10
    if "éxito"[0] != "é" or None is not None: return -11
    random.seed(5)
    u = random.random()
    if azar(5) != u or ruido(1,2,3) != ruido(1,2,3): return -12
    def agrega(x):
        return lambda y: x+y
    if agrega(3)(5) != 8: return -13
    x = 17
    if [x for x in range(3)] != [0,1,2] or x != 17: return -14
    if not 1 < 2 < 3 or 3 < 2 < 1/0 or 2 not in [1,2]: return -15
    if [x if x > 0 else -x for x in [-2, 3]] != [2,3]: return -16
    return r + adentro(y=2,x=1) + evalua(lambda x: x+a) + tabla[3][2] + d["x"] + tiempo
