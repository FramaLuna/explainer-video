# Add two vectors given as coordinate pairs. Slide the second arrow to the tip of the first and reveal the sum.
# es: Suma de vectores. Primero y segundo son pares cartesianos. Avance traslada la segunda flecha y revela la resultante.
# sample: progress 0.7
def vector_sum(x,y,size,progress=0.7,first=[3,1],second=[-1,2]):
    with move(x,y), scale(size):
        a,b=first
        c,d=second
        t=phase(progress,0,0.6)
        for i in range(-2,5):
            line(i,-1,i,4,color="#394761",width=2)
            if i>=-1:
                line(-2,i,4,i,color="#394761",width=2)
        line(c,d,a+c,b+d,color="#65d5ff",width=3,alpha=0.45)
        arrow(0,0,a,b,color="#65d5ff",width=7)
        arrow(0,0,c,d,color="#ff83ad",width=5,alpha=0.33)
        arrow(a*t,b*t,a*t+c,b*t+d,color="#ff83ad",width=7)
        arrow(0,0,a+c,b+d,color="#ffd065",width=8,alpha=phase(progress,0.5,0.8))
        circle(0,0,0.09,color="ink")

def draw(progress=0.7,first=[3,1],second=[-1,2]):
    view(-4,6,-1.4,4.4)
    vector_sum(0,0,1,progress,first,second)
