import barco
import camion
import ciudad
def bulto(x,y,i):
    c=["#eac9a4","#f89269","#7acdd8"][i%3]
    rect(x,y,0.79,0.74,color=c)
    rect(x+0.32,y,0.15,0.74,color="#513936",alfa=0.35)
    rect(x+0.08,y+0.13,0.16,0.08,color="#263340")
def dibuja(paso=0,viaje=0,caja=0,salida=0):
    vista(0,24,0,12)
    with opacidad(0.28):
        ciudad.ciudad(0,3,24,22,1,"#26384c")
    rect(0,0,24,3,color="#173655")
    for i in range(20):
        x=(i*5.3+tiempo*0.48)%24
        linea(x,0.4+i%4*0.56,min(24,x+0.72),0.4+i%4*0.56,color="#33637e",ancho=3)
    rect(0,0,9,3.77,color="#384659")
    rect(0,3.55,9,0.22,color="#92afc4")
    barco.barco(10+tramo(salida,0.1,1)*4.1,2,12,0)
    camion.camion(1,3.77,7,0)
    for x in [8.6,9.4]:
        linea(x,3.8,x,10.5,color="#88a6be",ancho=10)
    for i in range(6):
        linea(8.6+0.8*(i%2),4+i,9.4-0.8*(i%2),5+i,color="#88a6be",ancho=5)
    rect(0.8,10.45,20,0.24,color="#9eb7cb")
    t=tramo(viaje,0.24,0.76)
    zarpa=tramo(salida,0.1,1)*4.1
    u=1+13.3*t+zarpa
    v=4.6+3.1*tramo(viaje,0,0.24)-4.1*tramo(viaje,0.76,1)
    if caja>0:
        with opacidad(caja):
            camion.contenedor(u,v,5)
    if caja<1:
        for i in range(10):
            p=tramo(paso,i,i+1)
            a=1.27+i%5*0.92
            b=4.76+(1-int(i/5))*0.86
            ax=a+13.3*tramo(p,0.2,0.8)
            ay=entre(b,3.76+int(i/5)*0.86,p)+3.25*sin(pi*p)
            with opacidad(1-caja):
                bulto(ax,ay,i)
            if p>0 and p<1:
                linea(ax+0.39,ay+0.75,ax+0.39,10.48,color="#cee0e7",ancho=4)
                rect(ax,ay+0.74,0.79,0.11,color="#ffad48")
                rect(ax-0.1,10.25,1,0.45,color="#f47963")
    if caja>0:
        for x in [1.12,5.88]:
            a=x+13.3*t
            linea(a,10.5,a,v+2+tramo(salida,0,0.3)*2.6,color="#c6d7df",ancho=4)
        rect(1+13.3*t,v+2+tramo(salida,0,0.3)*2.6,5,0.22,color="#ec765a")
        rect(2.8+13.3*t,10.2,1.4,0.52,color="#ec765a")
    else:
        texto(4,1.9,str(int(paso))+" / 10",tam=92,color="#ffba5e")
