# Recta graduada entre mínimo y máximo. Avance ubica el cursor en una fracción del intervalo y paso separa marcas.
# muestra: avance 0.7
def rectanumerica(x,y,tam,avance=0.7,minimo=-5,maximo=5,paso=1):
    with mueve(x,y), escala(tam):
        flecha(-4,0,4,0,color="tinta",ancho=4)
        for i in range(int((maximo-minimo)/paso)+1):
            v=minimo+i*paso
            u=7.2*i*paso/(maximo-minimo)-3.6
            linea(u,-0.12,u,0.12,color="tinta",ancho=4)
            texto(u,-0.42,f"{int(v)}" if v==int(v) else f"{v:.1f}",tam=38)
        p=7.2*avance-3.6
        linea(-3.6,0,p,0,color="#65d5ff",ancho=8)
        circulo(p,0,0.115,color="#ffd065",brillo=12)
        texto(p,0.55,f"{minimo+avance*(maximo-minimo):.1f}",tam=54,color="#ffd065")

def dibuja(avance=0.7,minimo=-5,maximo=5,paso=1):
    vista(-4.25,4.25,-1.1,1.1)
    rectanumerica(0,0,1,avance,minimo,maximo,paso)
