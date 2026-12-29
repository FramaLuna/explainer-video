def dibuja(t=0):
    vista(-8,8,-4.5,4.5)
    texto(-7.2,3.65,"Dos fuentes, una onda",alinea="izquierda",tam=59,fuente="negrita")
    valores=[]
    for j in range(54):
        fila=[]
        for i in range(128):
            x,y=(i-64)/8,(j-27)/8
            a=sin(5*hypot(x-2,y)-6*t)
            b=sin(5*hypot(x+2,y)-6*t)
            fila.append(a+b)
        valores.append(fila)
    with recorta(-7.3,-3.9,14.6,6.7,radio=.3):
        mapa(-7.3,-3.9,14.6,6.7,valores,minimo=-2,maximo=2,suave=True,colores=["#5792ff","#11172c","#42edc6"])
        for x in [-1.82,1.82]:
            circulo(x,-.55,.105,color="tinta",brillo=16)
