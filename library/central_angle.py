# Sweep out a central angle. Set the final angle in degrees and the length of each radius.
# es: Ángulo central. Grados fija la apertura final, avance la fracción recorrida y radio la longitud de los lados.
# sample: progress 0.7
def central_angle(x,y,size,progress=0.7,degrees=155,radius=1.85):
    with move(x,y), scale(size):
        a=radians(degrees*progress)
        pts=[(radius*cos(i*a/120),radius*sin(i*a/120)) for i in range(121)]
        circle(0,0,radius,fill=False,stroke="#54647e",width=3)
        polygon([(0,0)]+pts,color="#65d5ff",alpha=0.15)
        path(pts,color="#65d5ff",width=7)
        for u,v in [pts[0],pts[-1]]:
            line(0,0,u,v,color="ink",width=5)
            circle(u,v,0.078,color="#65d5ff")
        path([(0.3*u,0.3*v) for u,v in pts],color="#ffd065",width=5)
        text(0.64*radius*cos(a/2),0.64*radius*sin(a/2),f"{degrees*progress:.1f}°",size=46,color="#ffd065")
        circle(0,0,0.06,color="#ffd065")

def draw(progress=0.7,degrees=155,radius=1.85):
    view(-4,4,-2.3,2.3)
    central_angle(0,0,1,progress,degrees,radius)
