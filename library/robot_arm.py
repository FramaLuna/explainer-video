# Swing a two-link robot arm. Set the shoulder and elbow angles in degrees and use grip to open the claw.
# es: Brazo articulado de dos eslabones. avance recorre el arco, hombro y codo ajustan ángulos en grados y pinza regula la apertura.
# sample: progress 0.7
def robot_arm(x,y,size,progress=0.7,shoulder=68,elbow=-94,grip=0.5):
    with move(x,y), scale(size):
        a=radians(shoulder-40*progress)
        b=a+radians(elbow+46*progress)
        u=4.8*cos(a)
        v=4.8*sin(a)
        p=u+4.3*cos(b)
        q=v+4.3*sin(b)
        rect(-1.65,-1.05,3.3,0.48,color="#526582",radius=0.12)
        polygon([(-1.2,-0.6),(1.2,-0.6),(0.55,0.25),(-0.55,0.25)],color="#91a6be")
        for l,m,r,s in [(0,0,u,v),(u,v,p,q)]:
            line(l,m,r,s,color="#36445c",width=px(1.04))
            line(l,m,r,s,color="#ff9947",width=px(0.76))
            line(l,m,r,s,color="#ffcd88",width=px(0.085))
        for i in [-1,1]:
            k=p+i*(0.25+grip*0.5)
            line(p,q,k,q-0.63,color="#91a6be",width=px(0.21))
            line(k,q-0.63,k,q-1.21,color="#47d4ee",width=px(0.18))
        for l,m in [(0,0),(u,v),(p,q)]:
            circle(l,m,0.65,color="#91a6be")
            circle(l,m,0.49,color="#243049")
            circle(l,m,0.18,color="#47d4ee")

def draw(progress=0.7,shoulder=68,elbow=-94,grip=0.5):
    view(-3,11,-3.5,5.8)
    robot_arm(0,0,1,progress,shoulder,elbow,grip)