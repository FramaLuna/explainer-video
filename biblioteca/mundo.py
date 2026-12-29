# Planisferio equidistante cilíndrico de Natural Earth. Avance enciende la tierra, tono fija su color.
# muestra: avance 0.7
costa = lee_json("costas.json")
def mundo(x,y,ancho,tono="#65c9af",avance=1):
    tinta = mezcla("#29485b",tono,avance)
    with mueve(x,y), escala(ancho/360):
        for isla in costa:
            poligono(isla,color=tinta)
def dibuja(avance=1,tono="#65c9af"):
    vista(-190,190,-95,95)
    for i in range(-180,181,30):
        linea(i,-90,i,90,color="#263447")
    for j in range(-90,91,30):
        linea(-180,j,180,j,color="#263447")
    mundo(0,0,360,tono,avance)
