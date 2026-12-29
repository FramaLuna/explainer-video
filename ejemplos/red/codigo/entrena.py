#@ bucle
for vuelta in range(1000):
    salida = red(entrada)
    error = distancia(salida, esperado)

    error.backward()

    for perilla in red.parameters():
        perilla -= ritmo * perilla.grad
#@ fin
