# One unit per addition. A line takes six units to fetch in this toy machine.
from timebar import timebar

values = [4, 8, 3, 7, 1, 9, 2, 6] + [(i*7+3)%10 for i in range(24)]
width = 8
delay = 6

def run(ahead):
    t = 0
    total = 0
    requests = {}
    reads = []
    intervals = []
    for i, value in enumerate(values):
        row = i // width
        if row not in requests:
            requests[row] = t
        ready = max(t, requests[row] + delay)
        if ready > t:
            intervals.append((t, ready, "alert"))
        if ahead and i % width == 1 and row < 3:
            requests[row+1] = ready
        reads.append((ready, i, total))
        total += value
        intervals.append((ready, ready+1, "secondary"))
        t = ready+1
    return requests, reads, intervals, t, total

runs = [run(False), run(True)]

def row_at(row, x, y, color, ink):
    for j in range(width):
        u = x + j * 1.38
        rect(u, y, 1.26, 1.16, color=color, radius=0.19)
        text(u+0.63, y+0.58, str(values[row*width+j]), size=42, color=ink, font="bold")

def stream(tick, ahead):
    es = language == "es"
    requests, reads, intervals, end, total = runs[int(ahead)]
    t = min(tick, end)
    text(1.2, 16.4, "Caché" if es else "Cache", align="left", size=53, font="bold")
    text(13.1, 2.8, "RAM", align="left", size=43, color="dim")
    for row in range(4):
        y = 6.3 - 1.33*row
        row_at(row, 1.2, y, "panel", "dim")
        if t >= requests[row]+delay:
            row_at(row, 1.2, y+8.2, "secondary", "paper")
    for row, start in requests.items():
        age = t-start
        if age < 0 or age >= delay:
            continue
        y = 6.3 - 1.33*row
        tone = "blue" if ahead and row else "alert"
        if age < 2:
            u = age/2
            path([(20,12.5),(14,12.5),(14,y+0.58),(12.4,y+0.58)],color=tone,width=9,trace=u)
            rect(19.55,12.1,0.85,0.85,color=tone,radius=0.2)
        else:
            u = smooth((age-2)/4)
            row_at(row, 1.2, y+8.2*u, tone, "paper")

    count = 0
    result = 0
    working = False
    for start, i, last in reads:
        if t >= start+1:
            result = last+values[i]
            count += 1
        elif t >= start:
            working = True
            u = t-start
            x = 1.83 + (i%width)*1.38
            y = 15.08 - (i//width)*1.33
            a = lerp(x,21.9,u)
            b = lerp(y,14,u)+2.1*sin(pi*u)
            circle(a,b,0.73,color="accent")
            text(a,b,str(values[i]),color="paper",size=48,font="bold")
            break
    text(30.7,16.5,("Suma" if es else "Sum")+f"   {count} / 32",align="right",size=42,color="dim")
    text(30.8,13.9,str(result),align="right",size=224,font="bold")
    status = ("Listo" if es else "Done") if t >= end else ("Sumando" if es else "Adding") if working else ("Esperando" if es else "Waiting")
    text(30.7,11.35,status,align="right",size=48,color="secondary" if working or t>=end else "alert")
    for j, color in enumerate(["alert","secondary","blue"]):
        if j==2 and not ahead: break
        y=8.5-j*1.12
        circle(20.2,y,0.22,color=color)
        text(20.9,y,(["Espera","Suma","Pedido anticipado"] if es else ["Waiting","Adding","Prefetch"])[j],align="left",size=40)
    if ahead:
        with opacity(0.5):
            timebar(1.2,1.64,29.6,0.35,runs[0][2],56,56)
        text(30.8,2.55,"Antes" if es else "Before",align="right",size=34,color="dim")
    text(30.7,4.2,f"{int(t)} / 56" + (" pulsos" if es else " ticks"),align="right",size=46,font="mono")
    timebar(1.2,0.52,29.6,0.78,intervals,t,56)


# One slot per core. A write goes through to RAM and invalidates peers.
# Each event keeps the state before it runs so playback can seek freely.
def experiment(operations):
    memory = values[:]
    slots = [-1,-1]
    events = []
    clock = 0
    for core,index,write in operations:
        row = index//width
        if write>=0:
            cost = 6
            kind = "write"
        elif slots[core]==row:
            cost = 1
            kind = "hit"
        else:
            cost = 7
            kind = "miss"
        events.append((clock,cost,core,index,kind,slots[:],memory[:],write))
        slots[core] = row
        if write>=0:
            memory[index] = write
            if slots[1-core]==row:
                slots[1-core] = -1
        clock += cost
    events.append((clock,0,core,index,"done",slots,memory,-1))
    return events

traces = [
    experiment([(0,i,-1) for i in [0,1,8,0,8,0]]),
    experiment([(0,i,-1) for i in [0,1,0,0,8,8]]),
    experiment([(0,0,-1),(1,0,-1),(0,0,9),(1,1,-1),(1,0,-1)])
]

def bank(data,row,y,tone,skip=-1):
    for j in range(width):
        if row*8+j==skip: continue
        x = 1.2+j*1.38
        rect(x,y,1.26,1.16,color=tone,radius=0.19)
        text(x+0.63,y+0.58,str(data[row*8+j]),size=42,color="dim" if tone=="panel" else "paper",font="bold")

def replay(t,mode):
    es = language=="es"
    shared = mode==3
    events = traces[mode-1]
    end = events[-1][0]
    t = min(t,end)
    current = events[0]
    spans = []
    for event in events[:-1]:
        start,cost,owner,address,kind,slots,data,new = event
        if kind=="write":
            spans.append((start,start+cost,"blue"))
        else:
            if cost>1: spans.append((start,start+6,"alert"))
            spans.append((start+cost-1,start+cost,"secondary"))
    for event in events:
        if event[0]<=t: current=event
    start,cost,core,index,kind,slots,data,new=current
    age=t-start
    row=index//8
    x=1.83+1.38*(index%8)
    dest=14.5-core*2.65
    source=7.6-row*1.33
    color="blue" if kind=="write" else "alert" if kind=="miss" and age<6 else "secondary"
    # Push in on the slots while two cores share a line.
    zoom=1+0.16*phase(t,6,12)*(1-phase(t,19,25)) if shared else 1+0.11*phase(t,0,7)*(1-phase(t,8,15))
    with move(0,17*(1-zoom)):
        with scale(zoom):
            for j in range(4):
                bank(data,j,7.6-1.33*j,"panel",index if kind=="write" and age>5.65 else -1)
            text(13.1,4.1,"RAM",size=42,align="left",color="dim")
            for j in range(2 if shared else 1):
                y=14.5-2.65*j
                name=("Núcleo " if es else "Core ")+str(j+1) if shared else ("Caché · una línea" if es else "Cache · one line")
                text(1.2,y+1.8,name,size=40,align="left",color="ink" if j==core else "dim")
                rect(1.2,y,10.92,1.16,color="panel",radius=0.19)
                if slots[j]>=0:
                    drop=phase(age,1,3) if kind=="miss" and j==core else phase(age,0,3) if kind=="write" and j!=core else 0
                    if drop<1:
                        with opacity(1-drop):
                            bank(data,slots[j],y-2*drop,"secondary" if j==0 else "blue",index if kind=="write" and j==core else -1)
            if kind=="miss" and age<6:
                if age<2:
                    u=age/2
                    # Carry the requested index from the core to its memory row.
                    xx=lerp(15.1,x,u)
                    yy=lerp(9.8,source+0.58,u)+0.75*sin(pi*u)
                    rect(xx-0.78,yy-0.68,1.56,1.36,color="alert",radius=0.23)
                    text(xx,yy,str(index),size=50,color="paper",font="bold")
                else:
                    bank(data,row,lerp(source,dest,(age-2)/4),"alert")
            elif kind=="write":
                u=phase(age,0,6)
                y=lerp(dest,source,u)
                rect(x-0.63,dest,1.26,1.16,color="accent",radius=0.19)
                text(x,dest+0.58,str(new),color="paper",size=42,font="bold")
                # The write travels beside the slots, away from their labels.
                xx=x+12.5*sin(pi*u)
                if u>0.025:
                    circle(xx,y+0.58,0.68,color="accent")
                    text(xx,y+0.58,str(new),color="paper",size=50,font="bold")
            elif cost:
                if kind=="miss": bank(data,row,dest,"secondary" if core==0 else "blue")
                u=phase(age,cost-1,cost)
                xx=lerp(x,18,u)
                yy=dest+0.58+0.7*sin(pi*u)
                circle(xx,yy,0.69,color="accent")
                text(xx,yy,str(data[index]),color="paper",size=48,font="bold")
    label=("Escribir" if es else "Write") if kind=="write" else ("Leer" if es else "Read")
    text(30.7,16.4,label+"  ["+str(index)+"]",align="right",size=54,color="ink",font="mono")
    value=new if kind=="write" else data[index]
    text(30.7,13.7,"?" if kind=="miss" and age<6 else str(value),size=204,align="right",font="bold",color=color)
    state=("Listo" if es else "Done") if not cost else ("Escritura" if es else "Write") if kind=="write" else ("Acierto" if es else "Hit") if kind=="hit" else ("Fallo" if es else "Miss")
    text(30.7,11.3,state,size=58,align="right",color="alert" if kind=="miss" else color)
    for j,event in enumerate(events[:-1]):
        left=18.6+j*2.05
        a,n,owner,address,action=event[:5]
        tone="blue" if action=="write" else "secondary" if n==1 else "alert"
        rect(left,7,1.8,1.7,color=tone if t>=a+n else "panel",radius=0.25)
        text(left+0.9,7.85,str(address),size=46,color="paper" if t>=a+n else "ink",font="bold")
        rect(left,6.55,1.8*phase(t,a,a+n),0.2,color="accent")
    text(18.6,9.45,("Índices" if es else "Indices"),size=40,align="left",color="dim")
    if mode==2:
        timebar(1.2,1.64,29.6,0.35,[(0,36,"dim")],36,36)
        text(30.7,2.5,"36",size=36,align="right",color="dim")
    text(30.7,4.1,str(int(t))+(" pulsos" if es else " ticks"),align="right",size=48,font="mono")
    timebar(1.2,0.52,29.6,0.78,spans,t,36 if not shared else 28)

def draw(tick=0,ahead=0,mode=0):
    view(0,32,0,18)
    if mode==0: stream(tick,ahead)
    else: replay(tick,int(mode))
