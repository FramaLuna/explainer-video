# Circuito serie. Centro y semiancho, avance en vueltas de corriente convencional, cierre del interruptor de 0 a 1 y color de la lámpara.
# muestra: avance 0.7
def pila(x,y,tam,color="tinta"):
    for lado in [-1,1]:
        h = tam*(0.65+0.27*lado)
        linea(x-h,y+lado*tam*0.23,x+h,y+lado*tam*0.23,color=color,ancho=mundo(0.11*tam))
    linea(x+1.2*tam,y+0.23*tam,x+1.6*tam,y+0.23*tam,color=color,ancho=4)
    linea(x+1.4*tam,y+0.03*tam,x+1.4*tam,y+0.43*tam,color=color,ancho=4)
    linea(x+1.2*tam,y-0.35*tam,x+1.6*tam,y-0.35*tam,color=color,ancho=4)

def interruptor(x,y,tam,cierre=1):
    a = radians(36*(1-cierre))
    linea(x-tam,y,x-tam+2*tam*cos(a),y+2*tam*sin(a),color="#75debd",ancho=mundo(0.11*tam))
    for lado in [-1,1]:
        circulo(x+lado*tam,y,0.13*tam,color="tinta")

def lampara(x,y,tam,prende=1,color="#ffbb58"):
    c = mezcla("#8ba2b4",color,prende)
    circulo(x,y,tam,color=mezcla("#121526",color,0.31*prende),borde=c,ancho=5,brillo=22*prende)
    d = 0.70*tam
    for lado in [-1,1]:
        linea(x-d,y-lado*d,x+d,y+lado*d,color=c,ancho=5)

def circuito(x,y,tam,avance=0,cierre=1,color="#ffbb58"):
    with mueve(x,y):
        r = tam
        encendida = 1 if cierre>=1 else 0
        for lado in [-1,1]:
            linea(-r,lado*0.046*r,-r,lado*0.5*r,color="#85a0b3",ancho=6)
            linea(lado*r,0.5*r,lado*0.24*r,0.5*r,color="#85a0b3",ancho=6)
            linea(r,lado*0.20*r,r,lado*0.5*r,color="#85a0b3",ancho=6)
        linea(-r,-0.5*r,r,-0.5*r,color="#85a0b3",ancho=6)
        if encendida:
            for i in range(24):
                t = (i/4+avance*6)%6
                u = max(-1,min(1,min(t-1,4-t)))
                v = max(-0.5,min(0.5,2.5-t))
                if t>=5:
                    v = t-5.5
                if abs(v)>0.21 or abs(u)<0.98:
                    circulo(u*r,v*r,r*0.027,color=color)
        pila(-r,0,0.2*r)
        interruptor(0,0.5*r,0.24*r,cierre)
        lampara(r,0,0.2*r,encendida,color)

def dibuja(avance=0,cierre=1,color="#ffbb58"):
    vista(-6,6,-3,3.5)
    circuito(0,0,4,avance,cierre,color)
