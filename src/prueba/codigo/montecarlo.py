puntos = [(azar(), azar()) for i in range(350)]

def dibuja(n=350):
    vista(-0.2,1.2,-0.1,1.25)
    rect(0,0,1,1,color=None,borde="tenue")
    dentro = 0
    for x, y in puntos[:int(n)]:
        ok = x*x+y*y <= 1
        dentro += int(ok)
        circulo(x,y,0.008,color="verde" if ok else "rosa")
    texto(0.5,1.13,f"π ≈ {4*dentro/max(n,1):.3f}",tam=52)
