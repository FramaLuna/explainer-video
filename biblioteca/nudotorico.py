# Nudo tórico. Avance recorre la curva, p y q son vueltas enteras coprimas, grosor es el radio del tubo y giro orienta la cámara en grados.
# muestra: avance 0.7
def nudotorico(x,y,z,tam,avance=0.7,p=2,q=3,grosor=0.11):
    avance=tramo(avance,0,1)
    pts=[]
    n=240
    for i in range(n+1):
        a=2*pi*i/n
        r=tam*(2+0.86*cos(q*a))
        pts.append((x+r*cos(p*a),y+r*sin(p*a),z+tam*0.86*sin(q*a)))
    # Cada tramo se dibuja una sola vez para evitar superficies superpuestas.
    a=2*pi*avance
    r=tam*(2+0.86*cos(q*a))
    fin=(x+r*cos(p*a),y+r*sin(p*a),z+tam*0.86*sin(q*a))
    j=int(n*avance)
    if j<n:
        tubo3([fin]+pts[j+1:],tam*grosor,color="#52b9e2")
    if j>0:
        tubo3(pts[:j]+[fin],tam*grosor,color="#fb8fba")
    esfera3(fin[0],fin[1],fin[2],tam*0.20,color="#ffd065",emite=0.5)

def dibuja(avance=0.7,p=2,q=3,grosor=0.11,giro=35):
    camara(giro,59,13,mira=(0,0,0),abertura=29)
    nudotorico(0,0,0,1,avance,p,q,grosor)
