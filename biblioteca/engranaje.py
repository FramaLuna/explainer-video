# Engranaje exterior. Radio primitivo, dientes, giro en grados, color y marca. En pareja, avance cuenta vueltas de entrada y salida indica dientes.
# muestra: avance 0.7
def perfil(radio, dientes, giro=0):
    n = int(dientes)
    paso = 2*pi/n
    modulo = 2*radio/n
    puntos = []
    for i in range(n):
        for f,h in [(-0.5,-1.16),(-0.32,-1.16),(-0.27,-0.55),(-0.215,0),(-0.11,0.91),(0.11,0.91),(0.215,0),(0.27,-0.55),(0.32,-1.16)]:
            a = radians(giro)+(i+f)*paso
            r = radio+h*modulo
            puntos.append((r*cos(a),r*sin(a)))
    return puntos

def rueda(x,y,radio,dientes=12,giro=0,color="#ffad55",marca=1,desfase=0):
    with mueve(x,y):
        fondo = "#111a2b"
        oscuro = mezcla(fondo,color,0.38)
        poligono(perfil(radio,dientes,giro),color=oscuro,borde=color,ancho=3)
        circulo(0,0,radio*0.70,color=fondo,borde=color,ancho=2)
        for i in range(6):
            a = radians(giro+i*60)
            linea(0,0,radio*0.72*cos(a),radio*0.72*sin(a),color=oscuro,ancho=mundo(radio*0.15))
        circulo(0,0,radio*0.29,color=oscuro,borde=color,ancho=3)
        circulo(0,0,radio*0.14,color=fondo,borde=color,ancho=2)
        a = radians(giro+90+desfase)
        linea(0.30*radio*cos(a),0.30*radio*sin(a),0.79*radio*cos(a),0.79*radio*sin(a),color=color,ancho=mundo(radio*0.085),alfa=marca)
        circulo(0.79*radio*cos(a),0.79*radio*sin(a),0.086*radio,color="tinta",alfa=marca)

def dibuja(avance=0,entrada=12,salida=24):
    a,b = int(entrada),int(salida)
    h = max(a,b)+3
    vista(-a*2-3,b*2+3,-h,h)
    rueda(-a,0,a,a,360*avance)
    rueda(b,0,b,b,180-180/b-360*avance*a/b,"#59dce6")
