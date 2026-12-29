def dibuja(valores=[8,13,21,34], nombre="Muestras", tono="verde"):
    vista(0,10,0,6)
    texto(5,5.3,nombre,tam=56,fuente="negrita")
    for i, v in enumerate(valores,1):
        y = 5-i
        texto(1.5,y,f"{i:02d}",fuente="mono",tam=40,color="tinta")
        rect(2.1,y-0.26,v/7,0.52,color=tono)
        texto(8.5,y,f"{v:5.1f}",tam=38,fuente="mono")
