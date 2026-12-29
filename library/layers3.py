# Orbit two triangles from the side to the front. Adjust their gap, add a turn in degrees or set second to 0 to hide the cyan triangle.
# es: Dos triángulos opacos en profundidad. avance lleva la cámara de perfil a frente, separacion abre las capas giro añade grados y segundo=0 oculta el celeste.
# sample: progress 0.7
def layers3(x,y,z,size, gap=2, second=1):
    for side in [-1,1]:
        if side==1 and second==0:
            continue
        c="#ff9947" if side==-1 else "#47d4ee"
        points=[(x+side*gap*size,y+side*b*size,z+h*size) for b,h in [(-2,-2.8),(5.8,-2.8),(2,3.3)]]
        mesh3(points,[(0,1,2)],[c])
        for i in range(3):
            tube3([points[i],points[(i+1)%3]],0.036*size,color=c,emit=0.6)
            sphere3(points[i][0],points[i][1],points[i][2],0.105*size,color=c,emit=0.5)

def draw(progress=0.6,gap=2,second=1,turn=0):
    camera(12+78*progress+turn,14*(1-progress),19,(0,0,0),30)
    layers3(0,0,0,1,gap,second)
