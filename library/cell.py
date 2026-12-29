# Rotate mitochondria around the nucleus of an animal cell. Set their count and the membrane color.
# es: Célula animal. avance rota las mitocondrias alrededor del núcleo, cantidad las cuenta, tono pinta la membrana.
# sample: progress 0.7
def cell(x=0,y=0,size=1,progress=0.7,count=6,tone="#65e1c5"):
    with move(x,y), scale(size):
        with group("membrane"):
            outline=[]
            for i in range(100):
                a=i*pi/50
                r=1+0.044*sin(5*a+progress)+0.039*cos(3*a)
                outline.append((5.2*r*cos(a),3.54*r*sin(a)))
            polygon(outline,color=radial("#274763","#153140"),stroke=tone,width=6)
        for i in range(85):
            a=i*2.4
            r=sqrt((i+1)/90)
            circle(4.9*r*cos(a),3.34*r*sin(a),0.05+0.02*cos(i),color="#81baa9",alpha=0.48)
        with group("reticulum"):
            for j in range(4):
                path([(-0.6+(1.64+j*0.2)*cos(i/13-1.3),(1.5+j*0.17)*sin(i/13-1.3)) for i in range(32)],color="#69cfd4",width=8)
        with group("nucleus"):
            circle(-0.6,0,1.36,color=radial("#8c75ce","#47387a"),stroke="#c3adff",width=5)
            circle(-0.84,0.19,0.46,color="#e1bef9")
        for j in range(int(count)):
            a=2*pi*j/count+progress*0.8
            with group("mitochondrion"+str(j)), move(3.85*cos(a),2.65*sin(a)), rotate(90+a*180/pi):
                ellipse(0,0,0.78,0.32,color="#ad5346",stroke="#ffbd79",width=4)
                path([(i*0.09-0.54,0.155*sin(i*1.6)) for i in range(13)],color="#ffe1a6",width=3)
def draw(progress=0.7,count=6,tone="#65e1c5"):
    view(-6,6,-4.1,4.1)
    cell(0,0,1,progress,count,tone)