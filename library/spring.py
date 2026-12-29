# Stretch a horizontal spring. Set the amplitude and an integer number of coils. Progress counts cycles.
# es: Resorte helicoidal horizontal. Largo y radio en unidades del dibujo, espiras enteras, avance en ciclos y amplitud de la elongación.
# sample: progress 0.7
def coil(x,y,length,radius=1,coils=9,color="#65d7e9"):
    for i in range(int(coils)):
        for half in range(2):
            pts = []
            for j in range(19):
                t = i+half*0.5+j/36
                pts.append((x+length*t/coils+0.23*radius*sin(2*pi*t),y+radius*cos(2*pi*t)))
            path(pts,color=mix(color,"#132035",0.55*half),width=px(0.11*radius))
    for end in [x,x+length]:
        line(end,y-radius*1.2,end,y+radius*1.2,color="ink",width=px(0.12*radius))

def draw(progress=0,amplitude=2,coils=9,color="#65d7e9"):
    view(-1,14,-4,4)
    length = 8+amplitude*cos(2*pi*progress)
    line(0,-1.3,13,-1.3,color="dim",width=4)
    coil(0,0,length,1,coils,color)
    rect(length+0.07,-1.24,2.5,2.48,color="#d6843a",stroke="#ffbe72",width=4,radius=0.17)
    circle(length+1.32,0,0.18,color="ink")
