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

def draw(tick=0, ahead=0):
    view(0, 32, 0, 18)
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
