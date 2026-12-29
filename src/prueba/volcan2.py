def dibuja(t=0):
    vista(-8,8,0,9)
    rect(-8,0,16,9,color=degrade("#472c31","#111526",90))
    poligono([(-8,1),(-5,2),(-.8,6),(.8,6),(5,2),(8,1),(8,0),(-8,0)],color="#503b40")
    for i in range(4):
        y = .4+i*.72
        poligono([(-7+i,y),(-3+i*.79,y+.8),(3-i*.79,y+.8),(7-i,y)],color="#70504a")
    elipse(0,1.35,2,.78,color=radial("#ffeb93","#fb5920"),brillo=22)
    camino([(0,1.4),(-.3,3.6),(.1,5),(.1,6.2)],suave=True,ancho=42,color="#ffac3e",trazo=.35+.65*tramo(t,0,.62),brillo=22)
    for i in range(40):
        u = (i/40+t)%1
        circulo(2*u*cos(i*2),6+u*(1+sin(i))+.3,u*.11,color="#ffbf64",alfa=tramo(t,.6,.84),brillo=12)
    texto(-7,7.75,"El magma asciende",alinea="izquierda",tam=54,fuente="negrita")
    flecha(5.5,3.25,1.7,1.8,color="#ffcf76",ancho=5)
    texto(5.3,3.7,"Cámara magmática",tam=37,color="#ffcf76")
