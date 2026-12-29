def dibuja():
    vista(0,12,0,6)
    datos = {i: 0 for i in range(10)}
    for i in range(500):
        datos[int(azar()*10)] += 1
    for k, n in datos.items():
        rect(k+1,0,0.9,n/13,color=rampa(k/9,["azul","violeta"]))
        texto(k+1.45,n/13+0.25,str(n),tam=34)
