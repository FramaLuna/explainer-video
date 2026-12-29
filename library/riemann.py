# Fill rectangles under y = height · x^power on [0,1]. Set the number of parts and sample each from left (0) to right (1).
# es: Área bajo y = altura · x^potencia en [0,1]. Avance llena los rectángulos, partes fija la cantidad y muestra indica el punto de evaluación de 0 a 1.
# sample: progress 0.7
def riemann(x,y,size,progress=0.7,parts=12,power=2,height=1,sample=0.5):
    with move(x,y), scale(size):
        n=max(1,int(parts))
        for i in range(n):
            h=3.6*height*((i+sample)/n)**power
            f=phase(progress*n,i,i+1)
            if f>0:
                rect(6*i/n,0,6/n,h*f,color=mix("#177399","#59e6cf",i/n),stroke="#111c2d",width=2)
                line(6*i/n,h*f,6*(i+1)/n,h*f,color="ink",width=3)
        arrow(-0.25,0,6.5,0,color="ink",width=3)
        arrow(0,-0.25,0,4.1,color="ink",width=3)
        path([(6*i/120,3.6*height*(i/120)**power) for i in range(121)],color="#ffd065",width=6)

def draw(progress=0.7,parts=12,power=2,height=1,sample=0.5):
    view(-1,7,-0.4,4.3)
    riemann(0,0,1,progress,parts,power,height,sample)
