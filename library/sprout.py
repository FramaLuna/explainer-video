# Grow roots, a stem and pairs of leaves from a seed. Set the leaf color with tone.
# es: Planta en germinación. avance de 0 a 1 desarrolla raíz, tallo y hojas, pares determina los nudos y tono pinta las hojas.
# sample: progress 0.92
def sprout(x=0,y=0,size=1,progress=0.92,pairs=4,tone="#7dda9e"):
    with move(x,y), scale(size):
        line(-3.3,0,3.3,0,color="#be8763",width=5)
        with group("root"):
            for j in range(9):
                a=(j-4)*0.31
                length=(2.3-abs(a)*0.45)*phase(progress,abs(a)*0.25,0.89)
                path([(0,0),(0.18*sin(a),-0.36*length),(length*sin(a),-length*cos(0.8*a))],smooth=True,color="#ebc490",width=6-abs(j-4)*0.8)
        with group("seed"):
            ellipse(0,-0.1,0.4,0.23,color="#bc7953",stroke="#edc494",width=3)
        h=4.65*phase(progress,0.12,1)
        line(0,0,0,h,color="#a1e1a2",width=10)
        for i in range(int(pairs)):
            y0=0.55+3.3*i/pairs
            k=phase(h,y0,y0+1.12)*(1-0.48*i/pairs)
            if k>0:
                for s in [-1,1]:
                    with group("leaf"+str(2*i+(s+1)//2)), move(0,y0), scale(k), rotate(s*(54-28*k)):
                        polygon([(s*2.36*j/24,0.53*sin(j*pi/24)) for j in range(25)]+[(s*2.36*j/24,-0.44*sin(j*pi/24)) for j in range(24,-1,-1)],color=mix(tone,"#236956",0.36 if s<0 else 0))
                        line(0,0,s*2.27,0,color="#d1f4b1",width=3)
                        for j in range(1,5):
                            line(s*0.38*j,0,s*(0.38*j+0.29),0.32*sin(j*0.6),color="#c5eda9",width=2)
def draw(progress=0.92,pairs=4,tone="#7dda9e"):
    view(-4,4,-2.7,5.35)
    sprout(0,0,1,progress,pairs,tone)