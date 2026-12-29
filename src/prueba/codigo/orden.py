a = [6, 2, 4, 8, 1, 7, 3, 5]
pasos = [a.copy()]
for fin in range(len(a)-1, 0, -1):
    for i in range(fin):
        if a[i] > a[i+1]:
            a[i], a[i+1] = a[i+1], a[i]
            pasos.append(a.copy())

def dibuja(avance=0):
    vista(0, 9, 0, 10)
    t = avance*(len(pasos)-1)
    i = int(t)
    for j, v in enumerate(entre(pasos[i], pasos[min(i+1,len(pasos)-1)], t-i)):
        rect(j+0.6, 0, 0.8, v, color=rampa(v/8, ["azul","verde"]), radio=0.1)
        texto(j+1, v+0.44, f"{v:.0f}", tam=36)
