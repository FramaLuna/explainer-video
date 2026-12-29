#@ lineal
def uno_por_uno(lista, x):
    for i in range(len(lista)):
        if lista[i] == x:
            return i
    return -1
#@ fin

#@ binaria
def binaria(lista, x):
    a, b = 0, len(lista) - 1
    while a <= b:
        medio = (a + b) // 2
        if lista[medio] == x:
            return medio
        if lista[medio] < x:
            a = medio + 1
        else:
            b = medio - 1
    return -1
#@ fin
