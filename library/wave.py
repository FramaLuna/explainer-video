# Send a transverse wave to the right. Set the amplitude and number of cycles. The marker follows one point in the medium.
# es: Onda transversal viajera. Ancho, amplitud, ciclos espaciales y avance en períodos hacia la derecha. La marca sigue un punto del medio.
# sample: progress 0.7
def wave(x,y,width,amplitude,cycles=2,progress=0,color="#60dce9",mark=0.42):
    line(x,y,x+width,y,color="dim",width=2)
    pts = []
    for i in range(241):
        t = i/240
        pts.append((x+t*width,y+amplitude*sin(2*pi*(t*cycles-progress))))
    path(pts,color=color,width=6)
    u = x+mark*width
    v = y+amplitude*sin(2*pi*(mark*cycles-progress))
    line(u,y-amplitude,u,y+amplitude,color="#ffb35d",width=3,dash=8)
    circle(u,v,0.014*width,color="#ffb35d",stroke="ink",width=3)

def draw(progress=0,amplitude=1.7,cycles=2,color="#60dce9",mark=0.42):
    view(-0.5,12.5,-3.5,3.5)
    wave(0,0,12,amplitude,cycles,progress,color,mark)
