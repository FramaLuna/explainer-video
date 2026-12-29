# Personas por filas. Avance destaca una fracción del total, columnas controla el ancho de cada fila.
# muestra: avance 0.7
def persona(x,y,alto,tono):
    with mueve(x,y), escala(alto):
        circulo(0,0.85,0.135,color=tono)
        rect(-0.17,0.3,0.34,0.38,color=tono,radio=0.08)
        for lado in [-1,1]:
            rect(lado*0.095-0.065,0,0.13,0.4,color=tono,radio=0.05)
def multitud(x,y,ancho,cantidad=50,columnas=10,avance=1,tono="#6bd8b3"):
    w=ancho/columnas
    for i in range(int(cantidad)):
        persona(x+(i%columnas+0.5)*w,y+int(i/columnas)*w*1.12,w,mezcla("#374559",tono,tramo(avance*cantidad,i,i+1)))
def dibuja(avance=1,cantidad=50,columnas=10,tono="#6bd8b3"):
    vista(0,columnas,-0.3,int((cantidad-1)/columnas)*1.12+1.3)
    multitud(0,0,columnas,cantidad,columnas,avance,tono)
