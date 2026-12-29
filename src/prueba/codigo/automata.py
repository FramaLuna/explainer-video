N = 41
filas = [[int(i == N//2) for i in range(N)]]
for j in range(20):
    a = filas[-1]
    filas.append([int(a[i-1] != (a[i] or a[(i+1)%N])) for i in range(N)])

def dibuja(pasos=21):
    vista(0,N,0,21)
    for y, fila in enumerate(filas[:int(pasos)]):
        for x, v in enumerate(fila):
            if v: rect(x,20-y,0.94,0.94,color="verde")
