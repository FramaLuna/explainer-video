def dibuja(t=0):
    vista(0,16,0,9)
    rect(0,0,16,9,color=degrade("#132e40","#0b1625",40))
    svg("M0 1L3 2 4 4 3 6 7 8 10 6 12 7 15 6 16 3 14 0H0Z",color="#2b504a",borde="#619485")
    for i in range(5):
        camino([(0,1+i*.2),(4,2.6+i*.28),(9,.4+i*.27),(16,3+i*.32)],suave=True,color="#426c5b")
    sitios = [(2.5,2.1),(5.7,5.1),(9.1,4.3),(13.4,6)]
    camino(sitios,suave=True,color="#88b5bd",raya=18,ancho=4)
    camino(sitios,suave=True,color="#ffe893",punta="flecha",ancho=9,trazo=t,brillo=12)
    nombres = ["Puerto","Sierra","Valle","Faro"]
    for i,(x,y) in enumerate(sitios):
        circulo((x,y),.14,color="#ffe893",borde="noche",ancho=4)
        texto(x-.35 if i==0 else x,y+.8 if i==0 else y-.56 if i==3 else y+.53,nombres[i],tam=42,fuente="negrita",sombra=8)
    texto(1,8,"Ruta costera",tam=64,alinea="izquierda",fuente="negrita")
