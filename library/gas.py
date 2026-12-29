# Move ideal gas particles without collisions between them. Set the particle count and speed and use progress as time.
# es: Gas ideal sin choques entre partículas. Esquina inferior izquierda, ancho, alto, cantidad y rapidez relativa. Avance en unidades de tiempo.
# sample: progress 0.7
def reflect(u,length):
    return length-abs(u%(2*length)-length)

def gas(x,y,width,height,count=55,progress=0,speed=1,color="#65d7e9"):
    r = min(width,height)*0.018
    rect(x,y,width,height,color="#172437",stroke="#7c97b1",width=5)
    for i in range(int(count)):
        a = 2*pi*((i*0.618034)%1)
        v = speed*(0.7+((i*0.3463)%1))
        c = mix(color,"#ffc06b",min(1,max(0,v-1)))
        for j in range(3):
            t = (progress-j*0.045)*v
            u = reflect(11.71*i+cos(a)*t,width-2*r)
            w = reflect(7.27*i+sin(a)*t,height-2*r)
            circle(x+r+u,y+r+w,r*(1-0.17*j),color=c,alpha=1-0.4*j)

def draw(progress=0,count=55,speed=1,color="#65d7e9"):
    view(-0.4,10.4,-0.4,5.4)
    gas(0,0,10,5,count,progress,speed,color)
