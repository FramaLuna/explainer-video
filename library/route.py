# Follow consecutive x,y pairs by distance. Set the line width in pixels with flow.
# es: Ruta por pares x,y consecutivos. Avance por distancia, ancho proporcional al caudal en píxeles.
# sample: progress 0.7
def route(x,y,size,points,progress=1,flow=9,tone="#ffbb54"):
    pairs=[(x+size*points[i],y+size*points[i+1]) for i in range(0,len(points)-1,2)]
    dist=[0]
    for i in range(1,len(pairs)):
        a,b=pairs[i-1]
        u,v=pairs[i]
        dist.append(dist[-1]+sqrt((a-u)**2+(b-v)**2))
    step=progress*dist[-1]
    path(pairs,color=tone,width=flow,alpha=0.22)
    a,b=pairs[0]
    for i in range(1,len(pairs)):
        u,v=pairs[i]
        t=phase(step,dist[i-1],dist[i])
        if t>0:
            m,n=lerp(a,u,t),lerp(b,v,t)
            line(a,b,m,n,color=tone,width=flow)
            a,b=m,n
    circle(a,b,size*0.18,color=tone,glow=18)
    circle(a,b,size*0.09,color="ink")
def draw(progress=1,flow=14,points=[1,2,4,5,8,4,10,6,13,3,15,4],tone="#ffbb54"):
    view(0,16,0,8)
    route(0,0,1,points,progress,flow,tone)
