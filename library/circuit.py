# Close a switch from 0 to 1 and light a bulb. Each unit of progress sends conventional current once around the loop.
# es: Circuito serie. Centro y semiancho, avance en vueltas de corriente convencional, cierre del interruptor de 0 a 1 y color de la lámpara.
# sample: progress 0.7
def battery(x,y,size,color="ink"):
    for side in [-1,1]:
        h = size*(0.65+0.27*side)
        line(x-h,y+side*size*0.23,x+h,y+side*size*0.23,color=color,width=px(0.11*size))
    line(x+1.2*size,y+0.23*size,x+1.6*size,y+0.23*size,color=color,width=4)
    line(x+1.4*size,y+0.03*size,x+1.4*size,y+0.43*size,color=color,width=4)
    line(x+1.2*size,y-0.35*size,x+1.6*size,y-0.35*size,color=color,width=4)

def switch(x,y,size,closure=1):
    a = radians(36*(1-closure))
    line(x-size,y,x-size+2*size*cos(a),y+2*size*sin(a),color="#75debd",width=px(0.11*size))
    for side in [-1,1]:
        circle(x+side*size,y,0.13*size,color="ink")

def lamp(x,y,size,lit=1,color="#ffbb58"):
    c = mix("#8ba2b4",color,lit)
    circle(x,y,size,color=mix("#121526",color,0.31*lit),stroke=c,width=5,glow=22*lit)
    d = 0.70*size
    for side in [-1,1]:
        line(x-d,y-side*d,x+d,y+side*d,color=c,width=5)

def circuit(x,y,size,progress=0,closure=1,color="#ffbb58"):
    with move(x,y):
        r = size
        lit = 1 if closure>=1 else 0
        for side in [-1,1]:
            line(-r,side*0.046*r,-r,side*0.5*r,color="#85a0b3",width=6)
            line(side*r,0.5*r,side*0.24*r,0.5*r,color="#85a0b3",width=6)
            line(r,side*0.20*r,r,side*0.5*r,color="#85a0b3",width=6)
        line(-r,-0.5*r,r,-0.5*r,color="#85a0b3",width=6)
        if lit:
            for i in range(24):
                t = (i/4+progress*6)%6
                u = max(-1,min(1,min(t-1,4-t)))
                v = max(-0.5,min(0.5,2.5-t))
                if t>=5:
                    v = t-5.5
                if abs(v)>0.21 or abs(u)<0.98:
                    circle(u*r,v*r,r*0.027,color=color)
        battery(-r,0,0.2*r)
        switch(0,0.5*r,0.24*r,closure)
        lamp(r,0,0.2*r,lit,color)

def draw(progress=0,closure=1,color="#ffbb58"):
    view(-6,6,-3,3.5)
    circuit(0,0,4,progress,closure,color)
