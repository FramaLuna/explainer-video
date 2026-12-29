# Swing a simple pendulum. Set the amplitude in degrees from vertical and progress in small-angle periods.
# es: Péndulo simple. Origen en el pivote, largo del hilo, ángulo y amplitud en grados desde la vertical, avance en ciclos de oscilación pequeña.
# sample: progress 0.7
def pendulum(x,y,length,angle=20,color="#ffa959",amplitude=28):
    a = radians(angle)
    u,v = x+length*sin(a),y-length*cos(a)
    pts = []
    for i in range(61):
        b = radians(amplitude*(i/30-1))
        pts.append((x+length*sin(b),y-length*cos(b)))
    path(pts,color=color,width=3,alpha=0.5)
    line(x,y,x,y-length,color="dim",width=2,dash=10)
    line(x,y,u,v,color="ink",width=5)
    line(x-0.18*length,y,x+0.18*length,y,color="dim",width=9)
    circle(x,y,length*0.034,color="ink")
    circle(u,v,length*0.105,color=radial(color,mix(color,"#112238",0.45)),stroke=color,width=4)
    circle(u-length*0.035,v+length*0.04,length*0.019,color="ink")

def draw(progress=0,amplitude=28,color="#ffa959"):
    view(-6,6,-6,0.65)
    pendulum(0,0,5,amplitude*cos(2*pi*progress),color,amplitude)
