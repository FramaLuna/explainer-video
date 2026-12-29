# Pirámide de población. Series por edad ascendente, años por franja y avance del crecimiento.
# muestra: avance 0.7
def piramide(x,y,ancho,izq,der,paso=10,avance=1):
    mayor=1
    for i in range(len(izq)):
        mayor=max(mayor,max(izq[i],der[i]))
    h=ancho*0.58/len(izq)
    for i in range(len(izq)):
        a=ancho*0.43*izq[i]*avance/mayor
        b=ancho*0.43*der[i]*avance/mayor
        v=y+i*h
        rect(x-ancho*0.055-a,v,a,h*0.84,color="#59bfe2")
        rect(x+ancho*0.055,v,b,h*0.84,color="#f48e72")
        rotulo=str(int(i*paso))+"+" if i==len(izq)-1 else str(int(i*paso))+"–"+str(int((i+1)*paso-1))
        texto(x,v+h*0.42,rotulo,tam=mundo(h*0.44))
def dibuja(avance=1,izq=[60,72,64,49,44,38,26,13,4],der=[57,70,63,51,46,41,33,21,9],paso=10):
    vista(-8,8,0,9)
    piramide(0,0.45,14,izq,der,paso,avance)
