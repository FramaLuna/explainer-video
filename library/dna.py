# Twist the double helix one full turn. Set the number of base pairs and pull the strands apart with opening.
# es: Doble hélice esquemática. pares indica cuántos peldaños hay, avance gira una vuelta, apertura separa las hebras.
# sample: progress 0.7
def dna(x=0,y=0,size=1,pairs=25,progress=0.7,opening=0):
    with move(x,y), scale(size):
        for plane in [-1,0,1]:
            for i in range(int(pairs)):
                a=i*2*pi/10.5+progress*2*pi
                u=(i-(pairs-1)/2)*0.52
                v=1.72*cos(a)*(1-0.78*opening)+opening*2.72
                if plane==0:
                    for s in [-1,1]:
                        color=["#ffbe66","#8b93ee","#fb8197","#89e0b2"][(i*i+i//2+(s+1))%4]
                        line(u,s*opening*min(0.68,abs(v)*0.6),u,s*v,color=color,width=px(0.15))
                else:
                    for s in [-1,1]:
                        if (s*sin(a)>=0) == (plane>0):
                            color="#5ce4d0" if s==1 else "#73a9fa"
                            if plane<0:
                                color=mix(color,"#102843",0.42)
                            if i<pairs-1:
                                path([(u+0.052*j,s*(1.72*cos(a+j*2*pi/105)*(1-0.78*opening)+opening*2.72)) for j in range(11)],color=color,width=px(0.23))
                            circle(u,s*v,0.162,color=color)
def draw(pairs=25,progress=0.7,opening=0):
    w=pairs*0.26+0.4
    view(-w,w,-4.1,4.1)
    dna(0,0,1,pairs,progress,opening)