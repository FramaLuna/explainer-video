
oro = "#ffad55"
agua = "#59dce6"
lila = "#bb98ff"

def cuerpo(x,r,n,g,c):
    for z in [-0.42,0.42]:
        cilindro3(x,0,z,0.86*r,0.14,color=c)
    cilindro3(x,0,0,0.84*r,0.88,color=c)
    for i in range(n):
        a = radians(g+360*i/n)
        with mueve3(x+r*0.96*cos(a),r*0.96*sin(a),0), gira3(g+360*i/n,(0,0,1)):
            caja3(0,0,0,0.72,0.41,0.89,color=c)
    cilindro3(x,0,0.5,0.65*r,0.08,color="#263850")
    for i in range(6):
        a = radians(g+60*i)
        with mueve3(x+0.34*r*cos(a),0.34*r*sin(a),0.55), gira3(g+60*i,(0,0,1)):
            caja3(0,0,0,0.68*r,0.15*r,0.08,color=c)
    cilindro3(x,0,0.56,r*0.28,0.28,color=c)
    cilindro3(x,0,0,0.28,3.6,color="#a4b6d3")
    a = radians(g+90+7.5*(n/12-1))
    cilindro3(x+0.78*r*cos(a),0.78*r*sin(a),0.51,0.08*r,0.08,color="tinta")

def dibuja(vuelta=0,abre=0,alto=32):
    camara(22*(1-abre),alto,21,mira=(0,0,0),abertura=30)
    caja3(0,0,-1.72,14,9.6,0.4,color="#314967")
    for x in [-6.5,6.5]:
        for y in [-4.2,4.2]:
            cilindro3(x,y,-1.47,0.18,0.16,color="#b9cbe1")
    cuerpo(-4,2,12,vuelta*360,oro)
    cuerpo(2,4,24,-7.5-vuelta*180,agua)
    if abre < 1:
        caja3(0,0,2+abre*8,14,9.6,0.24,color="#6982a2",alfa=0.65*(1-abre))
