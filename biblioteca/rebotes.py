# Rayo en una cavidad con espejos planos. avance recorre la trayectoria, angulo es la dirección inicial en grados y rebotes limita las reflexiones.
# muestra: avance 0.7
def rebotes_luz(x,y,tam,avance=0.7,angulo=34,rebotes=5):
    with mueve(x,y), escala(tam):
        for k in [-1,1]:
            linea(-7,k*3.5,7,k*3.5,color="#60738a",ancho=11)
            linea(k*7,-3.5,k*7,3.5,color="#60738a",ancho=11)
        u=-5.6
        v=-1.8
        dx=cos(radians(angulo))
        dy=sin(radians(angulo))
        circulo(u,v,0.24,color="#ff9947",brillo=24)
        ruta=[]
        total=0
        for i in range(int(rebotes)+1):
            a=(7-u)/dx if dx>0 else (-7-u)/dx if dx<0 else 1e20
            b=(3.5-v)/dy if dy>0 else (-3.5-v)/dy if dy<0 else 1e20
            largo=min(a,b)
            p=u+dx*largo
            q=v+dy*largo
            ruta.append((u,v,p,q,largo))
            total+=largo
            if a<=b:
                dx=-dx
            if b<=a:
                dy=-dy
            u,v=p,q
        queda=total*avance
        for u,v,p,q,largo in ruta:
            t=min(1,queda/max(0.00001,largo))
            r=u+(p-u)*t
            s=v+(q-v)*t
            linea(u,v,r,s,color="#ffe194",ancho=5,brillo=10)
            if t<1:
                circulo(r,s,0.14,color="tinta",brillo=28)
                return
            circulo(p,q,0.13,color="#47d4ee",brillo=15)
            queda-=largo

def dibuja(avance=0.7,angulo=34,rebotes=5):
    vista(-8,8,-4,4)
    rebotes_luz(0,0,1,avance,angulo,rebotes)