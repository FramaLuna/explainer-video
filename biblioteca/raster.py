# Rasterización de dos triángulos. avance y celeste barren cada figura de izquierda a derecha, centros y borde regulan guías, prueba activa profundidad, inverso cambia el orden.
# muestra: avance 0.7
def cubre(x,y):
    return y>=-2.8 and y<=3.3 and x>=-2+4*(y+2.8)/6.1 and x<=5.8-3.8*(y+2.8)/6.1

def raster(x,y,tam,avance=0.75,celeste=0,centros=1,borde=1,prueba=1,inverso=0,foco=0,detalle=1,guia=1):
    with mueve(x,y), escala(tam):
        a="#ff9947"
        b="#47d4ee"
        n=max(1,int(detalle))
        for j in range(9*n):
            v=(j+0.5)/n-4.5
            for i in range(15*n):
                u=(i+0.5)/n-7.5
                uno=cubre(-u,v) and u<avance*10-6.5
                dos=cubre(u,v) and u<celeste*10-3.5
                c="#202835"
                if uno:
                    c=a
                if dos and (not uno or prueba>0.5 or inverso<0.5):
                    c=b
                r=0.465/n
                rect(u-r,v-r,2*r,2*r,color=c,radio=0.05/n)
                if centros>0:
                    circulo(u,v,0.059/n,color="#10151e" if uno or dos else "#8196ab",alfa=centros)
        for k in [-1,1]:
            if borde>0 and (k==-1 or celeste>0):
                puntos=[(k*-2,-2.8),(k*5.8,-2.8),(k*2,3.3)]
                for i in range(3):
                    u,v=puntos[i]
                    p,q=puntos[(i+1)%3]
                    linea(u,v,p,q,color=a if k==-1 else b,ancho=5,alfa=borde*guia)
                for u,v in puntos:
                    circulo(u,v,0.105,color="tinta",alfa=borde)
        if foco>0:
            for k in [-0.52,0.52]:
                linea(k,-1.52,k,-0.48,color='tinta',ancho=6,alfa=foco)
                linea(-0.52,k-1,0.52,k-1,color='tinta',ancho=6,alfa=foco)
            circulo(0,-1,0.11,color="tinta",alfa=foco)

def dibuja(avance=0.75,celeste=0,centros=1,borde=1,prueba=1,inverso=0,foco=0,detalle=1,guia=1):
    vista(-8,8,-4.7,4.7)
    raster(0,0,1,avance,celeste,centros,borde,prueba,inverso,foco,detalle,guia)