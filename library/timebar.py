# Grow a time bar from a list of (start, end, color) intervals on a shared scale.
# es: Armá una barra de tiempo con intervalos (inicio, fin, color) en una escala común.
# sample: progress 0.73
def timebar(x,y,width,height,events,clock,limit):
    rect(x,y,width,height,color="#233148",radius=0.08*height)
    for start,end,color in events:
        stop=min(end,clock,limit)
        if stop>start:
            rect(x+width*start/limit,y,width*(stop-start)/limit,height,color=color)
    head=x+width*min(clock,limit)/limit
    line(head,y-0.15*height,head,y+1.15*height,color="ink",width=4)

def draw(progress=0):
    view(0,16,0,8)
    for i,delay in enumerate([3,1]):
        events=[]
        for k in range(3):
            start=k*(delay+2)
            events.append((start,start+delay,"#ff7892"))
            events.append((start+delay,start+delay+2,"#59dfbf"))
        timebar(1,4.6-2.4*i,14,1.2,events,min(15*progress,3*(delay+2)),15)
    for x,c,label in [(4,"#ff7892","Espera" if language=="es" else "Wait"),(10,"#59dfbf","Trabajo" if language=="es" else "Work")]:
        circle(x-1.6,6.85,0.25,color=c)
        text(x,6.85,label,size=56)
