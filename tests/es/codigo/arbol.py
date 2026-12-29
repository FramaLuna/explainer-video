def rama(n, largo, angulo):
    linea(0,0,0,largo,color="verde",ancho=n+1)
    if n > 0:
        with mueve(0,largo):
            for signo in (-1,1):
                with gira(signo*angulo):
                    rama(n-1,largo*0.72,angulo)

def dibuja(angulo=26):
    vista(-5,5,0,7)
    rama(6,1.9,angulo)
