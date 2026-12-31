# Each event records the interval before and after one comparison.
items = [2,4,7,9,11,15,16,19,21,22,25,28,31,35,39]
target = 25

def search(binary):
    lo, hi = 0, len(items)-1
    events = []
    while lo <= hi:
        mid = (lo+hi)//2 if binary else lo
        left, right = lo, hi
        if items[mid] < target:
            lo = mid+1
        elif items[mid] > target:
            hi = mid-1
        else:
            lo, hi = mid, mid
        events.append((left,right,mid,lo,hi))
        if items[mid] == target: break
    return events

runs = [search(False), search(True)]

def draw(step=0,binary=0):
    view(0,32,0,18)
    es = language == "es"
    events = runs[int(binary)]
    j = min(int(step),len(events)-1)
    u = step-j
    lo,hi,mid,left,right = events[j]
    prev = events[j-1][2] if j else 0
    x = 2+2*lerp(prev,mid,smooth(phase(u,0,0.38)))
    a = smooth(phase(u,0.53,1))
    value = items[mid]
    match = value == target
    color = "secondary" if match else "accent"
    text(1.15,16.4,(("Binaria" if es else "Binary") if binary else ("Lineal" if es else "Linear")),size=54,align="left",font="bold")
    text(30.9,16.4,("Buscamos 25" if es else "Find 25"),size=54,align="right",color="accent",font="bold")
    # The length of the band is the number of candidates left.
    l,r = lerp(lo,left,a),lerp(hi,right,a)
    rect(1+2*l,6.7,2*(r-l+1),0.24,color=color,radius=0.12)
    for i,n in enumerate(items):
        active = lo<=i<=hi
        keep = left<=i<=right
        drop = 0 if keep else a if active else 1
        y = 8.55-3.25*drop
        if match and i==mid and u>=0.53: continue
        chosen = mid==i and u>=0.38
        fill = color if chosen else "panel" if drop==1 else "ink"
        rect(1.1+2*i,y-1.15,1.8,2.3,color=fill,radius=0.26)
        text(2+2*i,y,str(n),size=52,color="dim" if drop==1 and not chosen else "paper",font="bold")
    if binary and u<0.53:
        # Fold the remaining interval toward its midpoint.
        for edge in [lo,hi]:
            tip = lerp(2+2*edge,2+2*mid,phase(u,0,0.53))
            rect(tip-0.12,10.28,0.24,1.4,color="accent")
            line(tip,11,2+2*mid,11,color="accent",width=8)
    if not match or u<0.53:
        arrow(x,12.25,x,10.1,width=10,color=color)
    else:
        # Lift the survivor clear of the row.
        y = 8.55+3.05*a
        rect(x-0.9-0.6*a,y-1.15,1.8+1.2*a,2.3,color=color,radius=0.26)
        text(x,y,str(target),color="paper",size=52+22*a,font="bold")
    if u>=0.38:
        sign = "=" if match else "<" if value<target else ">"
        text(16,13.72,f"{value}  {sign}  {target}",size=114,color=color,font="bold")
    for k in range(2 if binary else 1):
        y=2.55-k*1.3
        amount = len(runs[0]) if binary and not k else step
        tone = "secondary" if k else "blue"
        label = ("Binaria" if es else "Binary") if k else ("Lineal" if es else "Linear")
        text(1.1,y,label,align="left",size=39,color=tone)
        for i in range(11):
            rect(4.5+i*2.13,y-0.32,2.02*phase(amount,i,i+1),0.8,color=tone,radius=0.13)
        text(30.7,y,str(int(amount)),align="right",size=50,font="mono")
