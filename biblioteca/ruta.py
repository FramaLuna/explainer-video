# Ruta por pares x,y consecutivos. Avance por distancia, ancho proporcional al caudal en píxeles.
# muestra: avance 0.7
def ruta(x,y,tam,puntos,avance=1,caudal=9,tono="#ffbb54"):
    pares=[(x+tam*puntos[i],y+tam*puntos[i+1]) for i in range(0,len(puntos)-1,2)]
    dist=[0]
    for i in range(1,len(pares)):
        a,b=pares[i-1]
        u,v=pares[i]
        dist.append(dist[-1]+sqrt((a-u)**2+(b-v)**2))
    paso=avance*dist[-1]
    camino(pares,color=tono,ancho=caudal,alfa=0.22)
    a,b=pares[0]
    for i in range(1,len(pares)):
        u,v=pares[i]
        t=tramo(paso,dist[i-1],dist[i])
        if t>0:
            m,n=entre(a,u,t),entre(b,v,t)
            linea(a,b,m,n,color=tono,ancho=caudal)
            a,b=m,n
    circulo(a,b,tam*0.18,color=tono,brillo=18)
    circulo(a,b,tam*0.09,color="tinta")
def dibuja(avance=1,caudal=14,puntos=[1,2,4,5,8,4,10,6,13,3,15,4],tono="#ffbb54"):
    vista(0,16,0,8)
    ruta(0,0,1,puntos,avance,caudal,tono)
