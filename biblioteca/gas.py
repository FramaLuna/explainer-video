# Gas ideal sin choques entre partículas. Esquina inferior izquierda, ancho, alto, cantidad y rapidez relativa. Avance en unidades de tiempo.
# muestra: avance 0.7
def rebote(u,largo):
    return largo-abs(u%(2*largo)-largo)

def gas(x,y,ancho,alto,cantidad=55,avance=0,rapidez=1,color="#65d7e9"):
    r = min(ancho,alto)*0.018
    rect(x,y,ancho,alto,color="#172437",borde="#7c97b1",ancho=5)
    for i in range(int(cantidad)):
        a = 2*pi*((i*0.618034)%1)
        v = rapidez*(0.7+((i*0.3463)%1))
        c = mezcla(color,"#ffc06b",min(1,max(0,v-1)))
        for j in range(3):
            t = (avance-j*0.045)*v
            u = rebote(11.71*i+cos(a)*t,ancho-2*r)
            w = rebote(7.27*i+sin(a)*t,alto-2*r)
            circulo(x+r+u,y+r+w,r*(1-0.17*j),color=c,alfa=1-0.4*j)

def dibuja(avance=0,cantidad=55,rapidez=1,color="#65d7e9"):
    vista(-0.4,10.4,-0.4,5.4)
    gas(0,0,10,5,cantidad,avance,rapidez,color)
