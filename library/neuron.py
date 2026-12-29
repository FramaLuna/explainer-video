# Follow an impulse along an unmyelinated axon. Highlight the membrane with focus and show or hide the labels.
# es: Neurona sin mielina. avance recorre el axón de 0 a 1, foco amplía su membrana y rotulos nombra las partes.
# sample: progress 0.7
def neuron(x=0,y=0,size=1,progress=0.55,focus=0,labels=1):
    with move(x,y), scale(size):
        def branch(a,b,d,l,n):
            u,v=a+l*cos(d),b+l*sin(d)
            path([(a,b),((a+u)/2+0.09*sin(d*8),(b+v)/2+0.08*cos(d*6)),(u,v)],smooth=True,color="#71dacf",width=2+n*2)
            if n:
                branch(u,v,d+0.42,l*0.69,n-1)
                branch(u,v,d-0.48,l*0.72,n-1)
            else:
                circle(u,v,0.056,color="#99eee2")
        with group("dendrites"):
            for i in range(7):
                branch(-5,0,1.18+i*0.65,1.21,3)
        with group("terminals"):
            for i in range(3):
                branch(5.6,0,(i-1)*0.84,1.12,2)
        with group("axon"):
            line(-5,0,5.65,0,color="#89eee0",width=px(0.38))
            line(-5,0,5.65,0,color="#174851",width=px(0.28))
        with group("soma"):
            polygon([(-5,1),(-3.9,0.34),(-2.9,0.16),(-2.9,-0.16),(-3.9,-0.34),(-5,-1)],color="#357f81")
            circle(-5,0,1.1,color=radial("#68d4bd","#286273"),stroke="#92e9db",width=4)
            circle(-5.15,0,0.58,color="#213355",stroke="#90aedc",width=3)
            circle(-5.25,0.13,0.19,color="#829eda")
        p=-3.7+9.3*progress
        with group("impulse"):
            for i in range(12):
                circle(p-i*0.09,0,0.23-i*0.012,color="#ffbc54",alpha=(1-i/12)**2)
            circle(p,0,0.19,color="#fff3ab",glow=22)
        with opacity(labels):
            text(-5,-3.65,"Dendritas" if language == "es" else "Dendrites",size=39,color="#92e9db")
            text(6.55,-3,"Terminales" if language == "es" else "Terminals",size=39,color="#92e9db")
            text(0.6,1.35,"Axón" if language == "es" else "Axon",size=44,color="#92e9db")
            line(0.6,0.97,0.6,0.31,color="#92e9db",width=3)
        if focus>0:
            with opacity(focus):
                circle(0.95,0,0.65+0.7*focus,fill=False,stroke="#ffce72",width=4)
                text(0.95,-2,"Membrana" if language == "es" else "Membrane",size=40,color="#ffce72")

def draw(progress=0.55,focus=0,labels=1):
    view(-9,9,-4.2,4.2)
    neuron(0,0,1,progress,focus,labels)