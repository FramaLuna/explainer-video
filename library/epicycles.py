# Trace a Fourier curve with rotating circles. Match each radius to a signed frequency and a starting phase in degrees.
# es: Círculos de Fourier. Avance en vueltas, radios, frecuencias con signo y fases iniciales en grados, en el mismo orden.
# sample: progress 0.7
def epicycles(x,y,size,progress=0.7,radii=[1.45,0.325,0.325],frequencies=[1,-4,6],phases=[0,0,0]):
    with move(x,y), scale(size):
        n=min(len(radii),min(len(frequencies),len(phases)))
        trail=[]
        for i in range(321):
            u,v=0,0
            for j in range(n):
                a=2*pi*progress*i/320*frequencies[j]+radians(phases[j])
                r=radii[j]
                p,q=u+r*cos(a),v+r*sin(a)
                if i==320:
                    c=ramp(j/max(1,n-1),["#62daff","#bc9bff","#ff83ad"])
                    circle(u,v,r,fill=False,stroke=c,width=3,alpha=0.7)
                    line(u,v,p,q,color=c,width=5)
                    circle(u,v,0.046,color=c)
                u,v=p,q
            trail.append((u,v))
        path(trail,color="#ffd065",width=5)
        circle(u,v,0.09,color="#ffd065",glow=12)

def draw(progress=0.7,radii=[1.45,0.325,0.325],frequencies=[1,-4,6],phases=[0,0,0]):
    view(-4.5,4.5,-2.6,2.6)
    epicycles(0,0,1,progress,radii,frequencies,phases)
