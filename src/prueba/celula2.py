def dibuja(t=0):
    vista(-8,8,-4.5,4.5)
    texto(-7.1,3.65,"La célula",tam=64,fuente="negrita",alinea="izquierda")
    with grupo("membrana"):
        elipse((0,-.2),5.4,3.15,color=radial("#22556b","#102432"),borde="#57dac5",ancho=7)
        elipse(0,-.2,5.25,3,relleno=False,color="#357a7a",ancho=3)
    for i in range(54):
        u = i*2.4 + t*.14
        r = sqrt(i/54)
        circulo(4.9*r*cos(u),-.2+2.6*r*sin(u),.05,color="#90fadd",alfa=.55)
    for x,y,g in [(2,1.4,-15),(-3,-1,34),(3.3,-.65,50),(-3,1.24,-34),(.8,-2,22)]:
        with mueve(x,y),gira(g+10*sin(t*5+x)):
            elipse(0,0,.85,.36,color="#763f29",borde="#ffb368",ancho=4)
            camino([(i/6-.58,.2*sin(i*2)) for i in range(8)],suave=True,color="#ffc077",ancho=4)
    with grupo("nucleo"),mueve(-.7,.1):
        circulo(0,0,1.45,color=radial("#76549e","#3c2959"),borde="violeta",ancho=5,brillo=18)
        circulo(.24*cos(t*5),.22*sin(t*5),.51,color="#e6befc")
    linea((.36,.83),(2.4,3.4),color="violeta")
    texto(2.6,3.4,"Núcleo",alinea="izquierda",color="violeta",tam=44)
    linea((4.7,-1.75),(5.6,-3.2),color="#57dac5")
    texto(5.6,-3.62,"Membrana",color="#57dac5",tam=42)
