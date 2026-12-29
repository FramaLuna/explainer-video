def dibuja(t=0):
    vista(-8,8,-4.5,4.5)
    texto(-7,3.48,"El pulso",tam=66,alinea="izquierda",fuente="negrita")
    k=1+.1*vaiven(t)
    corazon="M0 -2.8 C-1 -1.8 -3.3 0 -3.3 1.45 C-3.3 3.2 -1.1 3.6 0 2 C1.1 3.6 3.3 3.2 3.3 1.45 C3.3 0 1 -1.8 0 -2.8Z"
    with escala(k):
        svg(corazon,0,-.3,color=degrade("#a91348","#ff849a",80),brillo=36)
    onda=[(-7,0),(-4,0),(-3,.5),(-2,0),(-1,0),(-.5,-.45),(0,1.6),(.55,-1.5),(1,0),(2,0),(3,.5),(4,0),(7,0)]
    camino(onda,color="#50223a",ancho=13)
    camino(onda,color="tinta",ancho=6,trazo=.15+.85*t,brillo=15)
    texto(5.5,-3,"72 lpm",tam=52,fuente="mono",color="#ff96aa")
