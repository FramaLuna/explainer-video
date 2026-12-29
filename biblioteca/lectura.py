# Lectura de memoria por fila y columna desde cero. avance selecciona la fila, activa una columna y transporta el bit a la salida.
# muestra: avance 0.7
def lectura(x,y,tam,avance=0.7,fila=2,columna=5):
    with mueve(x,y), escala(tam):
        f=max(0,min(4,int(fila)))
        c=max(0,min(7,int(columna)))
        u=c*1.32-6.35
        v=3-f*1.25
        for i in range(8):
            p=i*1.32-6.35
            linea(p,-3.3,p,3.55,color="#394960",ancho=5)
        linea(-6.35,-3.3,6.2,-3.3,color="#394960",ancho=5)
        for j in range(5):
            q=3-j*1.25
            linea(-7.3,q,3.7,q,color="#394960",ancho=5)
            for i in range(8):
                p=i*1.32-6.35
                bit=(i*i+3*i*j+5*j+1)%7<3
                tono="#33435c"
                if j==f and avance*4>(i+1)/8:
                    tono="#226c83"
                    if i==c and avance>0.25:
                        tono="#c56834"
                rect(p-0.51,q-0.46,1.02,0.92,color=tono,radio=0.13)
                texto(p,q,"1" if bit else "0",tam=42)
        if avance>0.25:
            r=v+(-3.3-v)*tramo(avance,0.25,0.53)
            u+=0.66
            s=u+(6.2-u)*tramo(avance,0.53,1)
            linea(u-0.15,v,u,v,color='#ff9947',ancho=6)
            linea(u,v,u,r,color="#ff9947",ancho=6)
            linea(u,r,s,r,color="#ff9947",ancho=6)
            circulo(s,r,0.21,color='#ff9947',brillo=15)
            if avance<0.53:
                return
            circulo(s,r,0.52,color='#ff9947',brillo=15)
            texto(s,r,"1" if (c*c+3*c*f+5*f+1)%7<3 else "0",tam=44,color="#111828")

def dibuja(avance=0.7,fila=2,columna=5):
    vista(-8,8,-4.2,4.2)
    lectura(0,0,1,avance,fila,columna)