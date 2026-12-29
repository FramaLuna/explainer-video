# Población de individuos. avance interpola la proporción inicial y final de un rasgo, filas y columnas definen el censo.
# muestra: avance 0.7
def poblacion(x=0,y=0,tam=1,avance=0.7,inicial=0.1,final=0.8,filas=6,columnas=12):
    with mueve(x,y), escala(tam):
        n=int(filas*columnas)
        p=entre(inicial,final,avance)
        paso=1
        for candidato in [5,7,11,13,17,19,23]:
            if n%candidato!=0 and candidato<n/2:
                paso=candidato
        for k in range(n):
            i=(k*paso)%n
            a=i%columnas-(columnas-1)/2
            b=i//columnas-(filas-1)/2
            t=tramo(p*n,k,k+1)
            with mueve(a,b), gira(16*sin(i*42)), escala(1-0.27*sin(t*pi)):
                color=mezcla("#59bfae","#ffb155",t)
                for s in [-1,1]:
                    for j in [-1,0,1]:
                        linea(0,0.11*j,s*0.36,0.23*j,color="#98acbe",ancho=3)
                circulo(0,0.21,0.156,color="#b4ccdf")
                elipse(0,-0.05,0.27,0.33,color=color)
                linea(0,0.22,0,-0.36,color="#172a38",ancho=3)
                for s in [-1,1]:
                    circulo(0.14*s,0.02,0.055,color="#132436")
def dibuja(avance=0.7,inicial=0.1,final=0.8,filas=6,columnas=12):
    vista(-columnas/2,columnas/2,-filas/2,filas/2)
    poblacion(0,0,1,avance,inicial,final,filas,columnas)