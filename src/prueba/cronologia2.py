def dibuja(t=0):
    vista(0,16,0,9)
    texto(1,7.8,"Del telégrafo a Internet",tam=64,fuente="negrita",alinea="izquierda")
    linea(1,4.5,15,4.5,color="#3e3a4a",ancho=7)
    flecha(1,4.5,15,4.5,trazo=.1+.9*t,ancho=7,color=degrade("azul","violeta"))
    datos=[("1837","Telégrafo"),("1876","Teléfono"),("1895","Radio"),("1969","ARPANET"),("1989","Web")]
    for i,(fecha,evento) in enumerate(datos):
        x=1.9+3*i
        signo=1 if i%2==0 else -1
        activo=t>=i/5
        c = hsl(206+i*15,.74,.73) if activo else "#857f8c"
        linea(x,4.5,x,4.5+signo*.9,color=c,ancho=4)
        circulo(x,4.5,.15,color=c,brillo=18 if activo else 0)
        texto(x,4.5+1.45*signo,fecha,52,color=c,fuente="negrita")
        texto(x,4.5+2.04*signo,evento,tam=37)
