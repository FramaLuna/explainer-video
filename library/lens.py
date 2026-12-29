# Send an odd number of parallel rays through a converging thin lens with positive focal length.
# es: Lente delgada convergente. Centro, semialtura, distancia focal positiva, cantidad impar de rayos paralelos y avance del frente entre 0 y 1.
# sample: progress 0.7
def lens(x,y,radius,focal,rays=5,progress=1,color="#ffd47d"):
    with move(x,y):
        line(-1.4*focal,0,1.6*focal,0,color="dim",width=2,dash=9)
        pts = []
        for side in [-1,1]:
            for i in range(41):
                t = side*(i/20-1)
                pts.append((side*radius*0.22*(1-t*t),t*radius))
        polygon(pts,color="#285473",stroke="#74d3ea",width=4)
        for i in range(int(rays)):
            h = radius*0.84*(2*i/max(1,rays-1)-1)
            u = -1.35+2.85*progress
            line(-1.35*focal,h,min(0,u)*focal,h,color=color,width=4)
            if u>0:
                line(0,h,u*focal,(1-u)*h,color=color,width=4)
        circle(focal,0,0.05*radius,color="ink")
        text(focal,-0.22*radius,"F",size=36)

def draw(progress=1,focal=3.6,rays=5,color="#ffd47d"):
    view(-1.5*focal,1.65*focal,-2.55,2.55)
    lens(0,0,2.2,focal,rays,progress,color)
