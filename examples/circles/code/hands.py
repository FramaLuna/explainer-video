A="#65d5ff"
B="#ff83ad"
C="#ffd065"
D="#43516b"

def point(x,y,c,r=0.076):
    circle(x,y,r,color=c,glow=9)

def draw(turns=0.1, radius=1, second=0, shift=0, parts=0, trail=0, lengths=0, guide=0):

    a=2*pi*turns
    u,v=cos(a),sin(a)
    x=-1.88*(1-shift)*second
    h=1.88*(1-shift)+shift*u
    k=shift*v
    p,q=h+radius*u,k-radius*v
    zoom=1+0.34*(1-shift)+0.35*(1-second)
    view(-4.6/zoom,4.6/zoom,-2.48/zoom,2.48/zoom)
    for i in range(-8,9):
        if abs(i/2)<4.1/zoom:
            line(i/2,-2.18/zoom,i/2,2.18/zoom,color=D,alpha=0.32*phase(4.1/zoom-abs(i/2),0,0.25),width=1.5)
    for i in range(-4,5):
        if abs(i/2)<2.18/zoom:
            line(-4.1/zoom,i/2,4.1/zoom,i/2,color=D,alpha=0.32*phase(2.18/zoom-abs(i/2),0,0.25),width=1.5)
    line(-4.1/zoom,0,4.1/zoom,0,color=D,width=3)
    if parts*shift>0:
        with opacity(parts*shift):
            for X,Y,c in [(-2.98,v,A),(2.98,-radius*v,B)]:
                line(X,-1,X,1,color=D,width=4)
                for m in [-1,-0.5,0,0.5,1]:
                    line(X-0.09,m,X+0.09,m,color=D,width=3)
                line(X,0,X,Y,color=c,width=10)
                point(X,Y,c)
                text(X,1.32,f"{Y:.2f}" if abs(Y)>0.005 else "0.00",size=43,color=c)
    if guide>0:
        path([((1+radius)*cos(i*pi/90),(1-radius)*sin(i*pi/90)) for i in range(181)],color=C,width=5,alpha=guide)
    if trail>0:
        path([((1+radius)*cos(i*pi*trail/90),(1-radius)*sin(i*pi*trail/90)) for i in range(181)],color=C,width=6)
    for X,Y,R,T,c,f in [(x,0,1,a,A,1),(h,k,radius,-a,B,second)]:
        if f>0 and R>0.001:
            with opacity(f):
                circle(X,Y,R,fill=False,stroke=c,width=4,alpha=0.8)
                line(X,Y,X+R*cos(T),Y+R*sin(T),color=c,width=7)
                point(X,Y,c,0.049)
                point(X+R*cos(T),Y+R*sin(T),c)
    if parts>0:
        with opacity(parts):
            line(x,0,x+u,0,color=A,width=7)
            line(x+u,0,x+u,v,color=A,width=7)
            line(h,k,p,k,color=B,width=7)
            line(p,k,p,q,color=B,width=7)
            if shift<1:
                line(x+u,v,h+u,v,color=A,width=2,alpha=0.5*(1-shift))
                line(x+u,-v,h+u,-v,color=B,width=2,alpha=0.5*(1-shift))
    if shift>0:
        with opacity(shift):
            point(p,q,C,0.105)
    if lengths>0:
        with opacity(lengths):
            for X,Y,s,c in [(-3.23,-1.44,("Radio azul" if language == "es" else "Blue radius"),A),(-3.23,-1.95,f"{1:.1f}",A),(3.23,-1.44,("Radio rosa" if language == "es" else "Pink radius"),B),(3.23,-1.95,f"{radius:.1f}",B)]:
                text(X,Y,s,size=48,color=c,font="bold")
