def dibuja(t=0):
    vista(-8,8,-4.5,4.5)
    texto(-7,3.55,"Metamorfosis",tam=58,alinea="izquierda",fuente="negrita")
    with mueve(-3.6,-.25),gira(12*sin(t*pi)):
        a=forma_texto("O",420,"negrita")
        b=forma_texto("B",420,"negrita")
        morfa(a,b,t,color=degrade("#58daca","#79a5fa",36),brillo=21)
    with mueve(3.6,-.25):
        p=[(1.9*cos(i*tau/5+pi/2),1.9*sin(i*tau/5+pi/2)) for i in range(5)]
        cuadrado=[(-1.55,-1.55),(-1.55,1.55),(1.55,1.55),(1.55,-1.55)]
        poligono(morfa(p,cuadrado,t),color=degrade("naranja","#ff7aa6",45),sombra=24)
    texto_en([(-6,-3),(-4,-3.35),(-2,-3)],"Contornos",tam=40,color="violeta")
    texto(3.6,-3.23,"Vértices",tam=40,color="#ffb692")
