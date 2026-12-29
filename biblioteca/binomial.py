# Distribución binomial exacta. De 1 a 50 ensayos independientes con probabilidad exito, avance despliega las barras de izquierda a derecha.
# muestra: avance 0.7
def binomial(x,y,tam,avance=0.7,ensayos=16,exito=0.5):
    with mueve(x,y), escala(tam):
        n=min(50,max(1,int(ensayos)))
        p=max(0,min(1,exito))
        prob=[1]
        for j in range(n):
            izq=prob+[0]
            der=[0]+prob
            prob=[(1-p)*izq[i]+p*der[i] for i in range(j+2)]
        pico=0
        for valor in prob:
            pico=max(pico,valor)
        w=7.2/(n+1)
        for i in range(n+1):
            u=(i-n/2)*w
            h=3.1*prob[i]/pico*tramo(avance*(n+3),i,i+3)
            if h>0:
                rect(u-w*0.45,0,w*0.9,h,color=mezcla("#3884dc","#5ae3c7",prob[i]/pico))
            if i%max(1,int((n+9)/10)) == 0:
                texto(u,-0.26,f"{i}",tam=34)
        linea(-3.75,0,3.75,0,color="tinta",ancho=3)
        u=(n*p-n/2)*w
        linea(u,0,u,3.34,color="#ffd065",ancho=4)
        texto(u,3.62,f"media  {n*p:.1f}",color="#ffd065",tam=40)

def dibuja(avance=0.7,ensayos=16,exito=0.5):
    vista(-4.5,4.5,-0.6,4.1)
    binomial(0,0,1,avance,ensayos,exito)
