def dibuja(t=0):
    camara(5*t,35,15,(0,0,1.4),fondo="estudio",niebla=0.25*t)
    piso3(tam=9)
    for i,m in enumerate(["metal","vidrio","mate","plastico","madera","agua"]):
        x,y = (i%3-1)*2.65,2.35 if i<3 else -2.35
        esfera3(x,y,1,0.87,material=m)
        texto3(x,y,2.44,"plástico" if m=="plastico" else m,fuente="negrita",tam=32)
