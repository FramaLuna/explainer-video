# Billete con denominación y pila de monedas. Avance determina cuántas aparecen.
# muestra: avance 0.7
def dinero(x,y,ancho,valor=100,monedas=8,avance=1):
    with mueve(x,y), escala(ancho/10):
        rect(0,0,9,4,color="#65c9a6")
        rect(0.2,0.2,8.6,3.6,color="#285e58")
        rect(0.26,0.26,8.48,3.48,color="#65c9a6")
        for i in range(16):
            elipse(4,2,1.8-i*0.055,1.6-i*0.05,color="#337466" if i%2==0 else "#65c9a6")
        elipse(4,2,1.35,1.17,color="#275952")
        texto(4,2,str(int(valor)),tam=mundo(1),color="#eaffd9")
        for i in [1,8]:
            texto(i,2,"$",tam=mundo(1.1),color="#275952")
        for j in range(int(monedas*avance)):
            h=0.28*j
            elipse(8,h,2,0.57,color="#b77435")
            elipse(8,h+0.15,2,0.57,color="#ffd070")
            elipse(8,h+0.15,1.56,0.39,color="#edaa4d")
def dibuja(avance=1,valor=100,monedas=8):
    vista(-2,12,-1.5,5.5)
    dinero(0,0,10,valor,monedas,avance)
