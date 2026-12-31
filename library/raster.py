# Scan two triangles from left to right using progress and cyan. Toggle pixel centers, outlines and the depth test or reverse the draw order.
# es: Rasterización de dos triángulos. avance y celeste barren cada figura de izquierda a derecha, centros y borde regulan guías, prueba activa profundidad, inverso cambia el orden.
# sample: progress 0.7
def covers(x,y):
    return y>=-2.8 and y<=3.3 and x>=-2+4*(y+2.8)/6.1 and x<=5.8-3.8*(y+2.8)/6.1

def raster(x,y,size,progress=0.75,cyan=0,centers=1,stroke=1,test=1,reverse=0,focus=0,detail=1,guide=1,scan=0):
    with move(x,y), scale(size):
        a="#ff9947"
        b="#47d4ee"
        n=max(1,int(detail))
        for j in range(9*n):
            v=(j+0.5)/n-4.5
            for i in range(15*n):
                u=(i+0.5)/n-7.5
                one=covers(-u,v) and u<progress*10-6.5
                two=covers(u,v) and u<cyan*10-3.5
                c="#202835"
                if one:
                    c=a
                if two and (not one or test>0.5 or reverse<0.5):
                    c=b
                r=0.465/n
                rect(u-r,v-r,2*r,2*r,color=c,radius=0.05/n)
                if centers>0:
                    circle(u,v,0.059/n,color="#10151e" if one or two else "#8196ab",alpha=centers)
        if scan:
            for t,start,c in [(progress,-6.5,a),(cyan,-3.5,b)]:
                if 0<t<1:
                    x=start+10*t
                    rect(x-0.22,-4.5,0.22,9,color=c,alpha=0.38)
                    line(x,-4.5,x,4.5,color="ink",width=3)
        for k in [-1,1]:
            if stroke>0 and (k==-1 or cyan>0):
                points=[(k*-2,-2.8),(k*5.8,-2.8),(k*2,3.3)]
                for i in range(3):
                    u,v=points[i]
                    p,q=points[(i+1)%3]
                    t=phase(guide*3,i,i+1) if scan else 1
                    line(u,v,lerp(u,p,t),lerp(v,q,t),color=a if k==-1 else b,width=5,alpha=stroke if scan else stroke*guide)
                    if scan and 0<t<1:
                        circle(lerp(u,p,t),lerp(v,q,t),0.18,color="ink")
                for u,v in points:
                    if scan and guide==0:
                        u,v=lerp(0,u,stroke),lerp(0,v,stroke)
                    circle(u,v,0.15 if scan else 0.105,color="ink",alpha=stroke)
        if focus>0:
            for k in [-0.52,0.52]:
                line(k,-1.52,k,-0.48,color='ink',width=6,alpha=focus)
                line(-0.52,k-1,0.52,k-1,color='ink',width=6,alpha=focus)
            circle(0,-1,0.11,color="ink",alpha=focus)

def draw(progress=0.75,cyan=0,centers=1,stroke=1,test=1,reverse=0,focus=0,detail=1,guide=1,scan=0):
    view(-8,8,-4.7,4.7)
    raster(0,0,1,progress,cyan,centers,stroke,test,reverse,focus,detail,guide,scan)