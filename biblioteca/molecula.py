# Modelo de bolas y varillas. atomos por número atómico, posiciones en ternas xyz, enlaces por pares desde 0, avance gira la cámara.
# muestra: avance 0.7
def molecula(x=0,y=0,z=0,tam=1,atomos=[1,8,1],posiciones=[-1.42,0,-0.55,0,0,0.55,1.42,0,-0.55],enlaces=[0,1,1,2]):
    colores={1:"#e7f2ff",8:"#f25758",6:"#59647a",7:"#4c92ff",16:"#ffce49",17:"#68d788"}
    with mueve3(x,y,z), escala3(tam):
        for j in range(0,len(enlaces),2):
            a,b=int(enlaces[j])*3,int(enlaces[j+1])*3
            tubo3([(posiciones[k],posiciones[k+1],posiciones[k+2]) for k in [a,b]],0.14,color="#a2bdd4")
        for i,s in enumerate(atomos):
            with grupo("atomo"+str(i)):
                esfera3(posiciones[i*3],posiciones[i*3+1],posiciones[i*3+2],0.48 if s==1 else 0.72,color=colores[s] if s in colores else "#b796f4")
def dibuja(avance=0.7,atomos=[1,8,1],posiciones=[-1.42,0,-0.55,0,0,0.55,1.42,0,-0.55],enlaces=[0,1,1,2],distancia=5):
    camara(100*avance-50,16,distancia,abertura=36)
    molecula(0,0,0,1,atomos,posiciones,enlaces)