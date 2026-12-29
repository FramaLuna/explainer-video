# Trace a ray between flat mirrors. Set the initial angle in degrees and the maximum number of bounces.
# es: Rayo en una cavidad con espejos planos. avance recorre la trayectoria, angulo es la dirección inicial en grados y rebotes limita las reflexiones.
# sample: progress 0.7
def light_path(x,y,size,progress=0.7,angle=34,bounces=5):
    with move(x,y), scale(size):
        for k in [-1,1]:
            line(-7,k*3.5,7,k*3.5,color="#60738a",width=11)
            line(k*7,-3.5,k*7,3.5,color="#60738a",width=11)
        u=-5.6
        v=-1.8
        dx=cos(radians(angle))
        dy=sin(radians(angle))
        circle(u,v,0.24,color="#ff9947",glow=24)
        route=[]
        total=0
        for i in range(int(bounces)+1):
            a=(7-u)/dx if dx>0 else (-7-u)/dx if dx<0 else 1e20
            b=(3.5-v)/dy if dy>0 else (-3.5-v)/dy if dy<0 else 1e20
            length=min(a,b)
            p=u+dx*length
            q=v+dy*length
            route.append((u,v,p,q,length))
            total+=length
            if a<=b:
                dx=-dx
            if b<=a:
                dy=-dy
            u,v=p,q
        remaining=total*progress
        for u,v,p,q,length in route:
            t=min(1,remaining/max(0.00001,length))
            r=u+(p-u)*t
            s=v+(q-v)*t
            line(u,v,r,s,color="#ffe194",width=5,glow=10)
            if t<1:
                circle(r,s,0.14,color="ink",glow=28)
                return
            circle(p,q,0.13,color="#47d4ee",glow=15)
            remaining-=length

def draw(progress=0.7,angle=34,bounces=5):
    view(-8,8,-4,4)
    light_path(0,0,1,progress,angle,bounces)