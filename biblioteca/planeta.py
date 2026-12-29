# Planeta rocoso con corte radial. avance abre la sección, giro rota el corte en grados, radios son fracciones crecientes del radio total.
# muestra: avance 0.85
def planeta(x=0,y=0,tam=1,avance=0.85,giro=0,radios=[0.19,0.55,0.96],tono="#489cdd"):
    with mueve(x,y), escala(tam):
        with grupo("superficie"):
            circulo(0,0,3.42,color=radial(tono,"#123862"),borde="#6ecbe9",ancho=4)
            for u,v,r in [(-1.45,1.18,1.06),(-0.94,-0.53,0.74),(-0.84,-1.47,0.51),(1.31,1.02,1.15),(1.81,-1.8,0.51)]:
                poligono([(u+r*(1+0.17*sin(7*a)+0.12*cos(11*a))*cos(a),v+r*(1+0.2*sin(5*a))*sin(a)) for a in [i*pi/40 for i in range(80)]],color="#64bf98")
            for u,v,r in [(-1.6,1.82,0.82),(-0.72,1.58,0.92),(-1.72,-0.92,0.97),(0.32,-2.3,1.1),(1.6,0.85,1)]:
                elipse(u,v,r,0.1,color="#d8f4f8",alfa=0.72)
        if avance>0:
            with gira(giro):
                for i in [3,2,1,0]:
                    r=3.42 if i==3 else 3.42*radios[i]
                    with grupo(["interno","externo","manto","corteza"][i]):
                        pts=[(0,0)]
                        for j in range(81):
                            a=(j/40-1)*avance*1.94
                            pts.append((r*cos(a),r*sin(a)))
                        poligono(pts,color=["#fff1a3","#ffaf46","#d45c40","#a17963"][i])
                for s in [-1,1]:
                    linea(0,0,3.42*cos(avance*1.94),s*3.42*sin(avance*1.94),color="#ffdf9c",ancho=3)
def dibuja(avance=0.85,giro=0,radios=[0.19,0.55,0.96],tono="#489cdd"):
    vista(-4,4,-3.92,3.92)
    planeta(0,0,1,avance,giro,radios,tono)