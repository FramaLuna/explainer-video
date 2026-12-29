# Raise one weight and lower the other over a fixed pulley. Choose the rope color.
# es: Polea fija. Radio de la rueda, recorrido positivo si baja la carga izquierda, avance de 0 a 1 y color de la cuerda.
# sample: progress 0.7
def pulley(x,y,radius,travel=0,color="#f7bf62"):
    r = radius
    circle(x,y,0.94*r,color="#243c55",stroke="#81dce4",width=5)
    for i in range(5):
        a = 2*pi*i/5+travel/r
        line(x,y,x+0.82*r*cos(a),y+0.82*r*sin(a),color="#54859e",width=px(0.14*r))
    circle(x,y,0.21*r,color="#112030",stroke="ink",width=4)
    pts = [(x+r*cos(pi*i/50),y+r*sin(pi*i/50)) for i in range(51)]
    path(pts,color=color,width=px(0.07*r))
    for side in [-1,1]:
        u,v = x+side*r,y-2.2*r+side*travel
        line(u,y,u,v,color=color,width=px(0.07*r))
        rect(u-0.52*r,v-r,1.04*r,r,radius=0.08*r,color=mix("#162336",color,0.45),stroke=color,width=3)
        circle(u,v,0.085*r,color="ink")

def draw(progress=0.25,color="#f7bf62"):
    view(-5.4,5.4,-4.65,1.4)
    pulley(0,0,1,2*progress-1,color)
