# Subdivide a Koch curve 1 to 6 times. Raise the peaks of the last iteration with progress.
# es: Curva de Koch. Nivel es el número de subdivisiones (1 a 6), avance eleva los picos del último paso.
# sample: progress 0.7
def koch(x,y,size,progress=0.7,level=4):
    with move(x,y), scale(size):
        pts=[(-3.5,-1),(3.5,-1)]
        n=max(1,min(6,int(level)))
        for k in range(n):
            new=[pts[0]]
            for i in range(len(pts)-1):
                a,b=pts[i]
                c,d=pts[i+1]
                u,v=(c-a)/3,(d-b)/3
                h=sqrt(3)/2*(progress if k==n-1 else 1)
                for point in [(a+u,b+v),(a+1.5*u-h*v,b+1.5*v+h*u),(a+2*u,b+2*v),(c,d)]:
                    new.append(point)
            pts=new
        line(-3.5,-1,3.5,-1,color="#424f69",width=3)
        for i in range(4):
            m=(len(pts)-1)//4
            path(pts[i*m:(i+1)*m+1],color=ramp(i/3,["#54ddff","#ad96ff","#ff86a8"]),width=4)
        for u in [-3.5,3.5]:
            circle(u,-1,0.068,color="#ffd065")

def draw(progress=0.7,level=4):
    view(-4,4,-2.3,2.3)
    koch(0,0,1,progress,level)
