def dibuja(t=0):
    vista(0,16,0,9)
    texto(1,8,"Generación eléctrica",alinea="izquierda",tam=58,fuente="negrita")
    texto(15,8,"GWh",alinea="derecha",tam=36,color="tenue")
    nombres=["Solar","Eólica","Hidráulica","Biomasa"]
    valores=entre([22,51,78,13],[95,71,68,36],t)
    orden=[2,1,0,3] if t<.547 else [2,0,1,3] if t<.675 else [0,2,1,3] if t<.90 else [0,1,2,3]
    for j,i in enumerate(orden):
        y=6.1-1.5*j
        # Al intercambiar dos filas se recoge la anterior antes de desplegar la nueva.
        k=1
        for momento,a,b in [(.547,0,1),(.675,0,2),(.90,1,2)]:
            if i==a or i==b:
                k=min(k,suave(min(1,abs(t-momento)/.045)))
        c=["#ffad45","#53e8c7","#6ca1ff","#cfa0ff"][i]
        with grupo(nombres[i]),opacidad(k):
            texto(3.2,y,nombres[i],alinea="derecha",tam=41)
            rect(3.6,y-.4,valores[i]/10,.8,radio=.14,color=degrade(mezcla(c,"noche",.45),c))
            texto(3.9+valores[i]/10,y,str(int(valores[i])),tam=38,fuente="mono",alinea="izquierda",color=c)
