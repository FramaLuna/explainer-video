import membrana
oro="#ffbd54"
azul="#64c9ff"
def dibuja(fase=0,bloqueo=0,rotulos=1):
    vista(-8,8,-4,4)
    for i in range(3):
        x=5*(i-1)
        t=fase-i*1.2
        if bloqueo and i>0:
            t=0
        sale=tramo(t,1.15,1.42)
        entra=tramo(t,0,0.28)-tramo(t,1,1.15)
        vivo=tramo(t,0.32,0.87)-tramo(t,1.3,2.15)
        with grupo("zona"+str(i)):
            rect(x-2.5,-3.12,5,3.12,color=mezcla("#142739","#755028",vivo))
            membrana.membrana(x,0,1,1,entra,tramo(t,0.28,0.93),0,oro)
            for k in range(5):
                a=x-1.85+k*0.93
                texto(a,-1.68,"+" if vivo>0.42 else "−",tam=39,color=oro if vivo>0.42 else azul)
            if t>1:
                with opacidad(tramo(t,1,1.16)):
                    rect(x+1,-1.04,1.18,2.08,color="#142739")
                    for lado in [-1,1]:
                        linea(x+1.59+lado*(0.12+0.27*(sale-tramo(t,2.1,2.35))),-1.04,x+1.59+lado*(0.12+0.27*(sale-tramo(t,2.1,2.35))),1.04,color="#58a9cc",ancho=mundo(0.26))
                    h=-2.44+4.88*tramo(t,1.42,2.08)
                    circulo(x+1.59,h,0.22,color=azul)
                    texto(x+1.59,h,"+",tam=35,color="#102035")
            if bloqueo and i==1:
                rect(x-0.88,1.28,1.76,0.23,color="#f1798a")
            with opacidad(rotulos):
                texto(x,3.36,["Primer tramo","Segundo tramo","Tercer tramo"][i],tam=38,color="#c5cbd9")
            if t>=1 and t<2.38:
                texto(x,-3.58,"En recuperación",tam=35,color=azul)
            elif vivo>0.33:
                texto(x,-3.58,"Activo",tam=36,color=oro)
            else:
                texto(x,-3.58,"En reposo",tam=35,color="#acc1c9")
    for i in range(2):
        t=fase-i*1.2
        x=5*(i-1)
        if (not bloqueo or i==0) and t>0.74 and t<1.58:
            flecha(x+0.48,-2.91,x+0.92+3.38*tramo(t,0.74,1.24),-2.91,color=oro,ancho=6,alfa=1-tramo(t,1.35,1.58))