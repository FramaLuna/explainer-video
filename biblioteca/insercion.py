# Ordenamiento por inserción. avance de 0 a 1 desplaza las barras, valores es la lista de alturas positivas.
# muestra: avance 0.7
def insercion(x,y,tam,avance=0.62,valores=[6,2,8,4,1,7,3,5]):
    with mueve(x,y), escala(tam):
        n=len(valores)
        if n<1:
            return
        w=14/n
        h=5.6/max(1,max(valores))
        paso=min(n-1,int(avance*(n-1)))
        t=avance*(n-1)-paso
        linea(-7,-3,7,-3,color="#526582",ancho=4)
        for i in range(n):
            pos=i
            sig=i
            if i<=paso+1:
                pos=0
                sig=0
                for j in range(min(n,paso+2)):
                    if valores[j]<valores[i] or (valores[j] == valores[i] and j<i):
                        sig+=1
                        if j<=paso:
                            pos+=1
                if i==paso+1:
                    pos=i
            altura=valores[i]*h
            u=-7+w*(pos+(sig-pos)*suave(t)+0.5)
            v=-3
            c="#47d4ee" if i<=paso else "#394960"
            if i==paso+1:
                v+=0.48*sin(pi*t)
                c="#ff9947"
            rect(u-w*0.39,v,w*0.78,altura,color=c,radio=0.09)
            if i==paso+1:
                texto(u,-3.48,str(int(valores[i])),tam=40,color=c)
            else:
                texto(u,v+altura+0.38,str(int(valores[i])),tam=40)

def dibuja(avance=0.62,valores=[6,2,8,4,1,7,3,5]):
    vista(-8,8,-4,4)
    insercion(0,0,1,avance,valores)