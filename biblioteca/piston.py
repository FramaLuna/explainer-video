# Pistón en corte con biela y manivela. Centro del cigüeñal, radio de manivela, avance en vueltas desde arriba y largo de biela en radios (mayor que 1).
# muestra: avance 0.7
def piston(x,y,radio,avance=0,biela=3,color="#ffb75e"):
    r = radio
    a = avance*2*pi
    u,v = r*sin(a),r*cos(a)
    h = v+sqrt((biela*r)**2-u*u)
    with mueve(x,y):
        circulo(0,0,r,color="#1d3046",borde="#6998b0",ancho=4)
        rect(-r,h+0.45*r,2*r,(biela+1.9)*r-h-0.45*r,color=color,alfa=0.22)
        for lado in [-1,1]:
            linea(lado*r,1.1*r,lado*r,(biela+1.9)*r,color="#83a8bc",ancho=mundo(0.15*r))
        linea(-1.08*r,(biela+1.9)*r,1.08*r,(biela+1.9)*r,color="#83a8bc",ancho=mundo(0.15*r))
        linea(0,0,u,v,color=color,ancho=mundo(0.38*r))
        linea(u,v,0,h,color="#bfd7e7",ancho=mundo(0.22*r))
        rect(-0.93*r,h-0.45*r,1.86*r,0.90*r,color="#5b7893",borde="tinta",ancho=3)
        for i in [0.23,0.34]:
            linea(-0.92*r,h+i*r,0.92*r,h+i*r,color="#162233",ancho=4)
        for px,py in [(0,0),(u,v),(0,h)]:
            circulo(px,py,0.15*r,color="#142238",borde=color,ancho=4)

def dibuja(avance=0,biela=3,color="#ffb75e"):
    vista(-4,4,-1.4,biela+2.3)
    piston(0,0,1,avance,biela,color)
