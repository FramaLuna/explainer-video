import ship
import truck
import city
def crate(x,y,i):
    c=["#eac9a4","#f89269","#7acdd8"][i%3]
    rect(x,y,0.79,0.74,color=c)
    rect(x+0.32,y,0.15,0.74,color="#513936",alpha=0.35)
    rect(x+0.08,y+0.13,0.16,0.08,color="#263340")
def draw(step=0,trip=0,box=0,output=0):
    view(0,24,0,12)
    with opacity(0.28):
        city.city(0,3,24,22,1,"#26384c")
    rect(0,0,24,3,color="#173655")
    for i in range(20):
        x=(i*5.3+time*0.48)%24
        line(x,0.4+i%4*0.56,min(24,x+0.72),0.4+i%4*0.56,color="#33637e",width=3)
    rect(0,0,9,3.77,color="#384659")
    rect(0,3.55,9,0.22,color="#92afc4")
    ship.ship(10+phase(output,0.1,1)*4.1,2,12,0)
    truck.truck(1,3.77,7,0)
    for x in [8.6,9.4]:
        line(x,3.8,x,10.5,color="#88a6be",width=10)
    for i in range(6):
        line(8.6+0.8*(i%2),4+i,9.4-0.8*(i%2),5+i,color="#88a6be",width=5)
    rect(0.8,10.45,20,0.24,color="#9eb7cb")
    t=phase(trip,0.24,0.76)
    departure=phase(output,0.1,1)*4.1
    u=1+13.3*t+departure
    v=4.6+3.1*phase(trip,0,0.24)-4.1*phase(trip,0.76,1)
    if box>0:
        with clip(u,v,5*box,3):
            truck.container(u,v,5)
    if box<1:
        for i in range(10):
            p=phase(step,i,i+1)
            a=1.27+i%5*0.92
            b=4.76+(1-int(i/5))*0.86
            ax=a+13.3*phase(p,0.2,0.8)
            ay=lerp(b,3.76+int(i/5)*0.86,p)+3.25*sin(pi*p)
            with opacity(1-box):
                crate(ax,ay,i)
            if p>0 and p<1:
                line(ax+0.39,ay+0.75,ax+0.39,10.48,color="#cee0e7",width=4)
                rect(ax,ay+0.74,0.79,0.11,color="#ffad48")
                rect(ax-0.1,10.25,1,0.45,color="#f47963")
    if box>0:
        for x in [1.12,5.88]:
            a=x+13.3*t
            line(a,10.5,a,v+2+phase(output,0,0.3)*2.6,color="#c6d7df",width=4)
        rect(1+13.3*t,v+2+phase(output,0,0.3)*2.6,5,0.22,color="#ec765a")
        rect(2.8+13.3*t,10.2,1.4,0.52,color="#ec765a")
    else:
        text(4,1.9,str(int(step))+" / 10",size=92,color="#ffba5e")
