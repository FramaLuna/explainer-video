# Carrera de barras. Valores iniciales y finales por categoría, nombres separados por coma y avance interpolado.
# muestra: avance 0.7
def carrera(x,y,ancho,inicio,fin,nombres,avance=1):
    mayor=1
    for n in inicio:
        mayor=max(mayor,n)
    for n in fin:
        mayor=max(mayor,n)
    vals=[entre(inicio[i],fin[i],avance) for i in range(len(inicio))]
    h=ancho*0.48/len(vals)
    for i in range(len(vals)):
        fila=0
        for j in range(len(vals)):
            if i!=j:
                d=inicio[j]-inicio[i]
                e=fin[j]-fin[i]
                if d==0:
                    d=0.001*(i-j)
                if e==0:
                    e=0.001*(i-j)
                if d*e<0:
                    cruce=d/(d-e)
                    t=suave(tramo(avance,max(0,cruce-0.07),min(1,cruce+0.07)))
                    fila+=t if e>0 else 1-t
                elif d>0:
                    fila+=1
        v=y+(len(vals)-fila-0.5)*h
        w=ancho*0.68*vals[i]/mayor
        tono=["#62cfb7","#ef946e","#78b3fa","#c194f9","#efc961"][i%5]
        rect(x+ancho*0.19,v-h*0.31,w,h*0.62,color=tono)
        texto(x+ancho*0.08,v,nombres[i],tam=mundo(h*0.36),color=tono)
        texto(x+ancho*0.93,v,str(int(vals[i])),tam=mundo(h*0.4))
def dibuja(avance=1,inicio=[50,35,28,10],fin=[67,91,35,78],nombres="Sur,Norte,Este,Oeste"):
    vista(0,16,0,8)
    etiquetas=[]
    palabra=""
    for i in range(len(nombres)):
        if nombres[i] == ",":
            etiquetas.append(palabra)
            palabra=""
        else:
            palabra+=nombres[i]
    etiquetas.append(palabra)
    carrera(0.5,0.4,15,inicio,fin,etiquetas,avance)
