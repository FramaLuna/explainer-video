# Línea de tiempo con años ordenados a escala y cursor de avance entre los extremos.
# muestra: avance 0.7
def cronologia(x,y,ancho,fechas,avance=1,tono="#ffbb54"):
    linea(x,y,x+ancho,y,color="#35465b",ancho=6)
    linea(x,y,x+ancho*avance,y,color=tono,ancho=7)
    for i in range(len(fechas)):
        t=(fechas[i]-fechas[0])/(fechas[-1]-fechas[0])
        u=x+t*ancho
        c=tono if t<=avance else "#8395ae"
        h=ancho*0.09*(1-2*(i%2))
        linea(u,y,u,y+h*0.65,color=c,ancho=3)
        circulo(u,y,ancho*0.012,color=c)
        texto(u,y+h,str(int(fechas[i])),tam=mundo(ancho*0.045),color=c)
    circulo(x+ancho*avance,y,ancho*0.016,color="tinta",brillo=12)
def dibuja(avance=1,fechas=[1810,1816,1820,1826,1835,1853]):
    vista(0,16,0,8)
    cronologia(1.5,4,13,fechas,avance)
