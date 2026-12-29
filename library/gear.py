# Mesh two gears. Set input and output tooth counts. Each unit of progress turns the input gear once.
# es: Engranaje exterior. Radio primitivo, dientes, giro en grados, color y marca. En pareja, avance cuenta vueltas de entrada y salida indica dientes.
# sample: progress 0.7
def profile(radius, teeth, turn=0):
    n = int(teeth)
    step = 2*pi/n
    module = 2*radius/n
    points = []
    for i in range(n):
        for f,h in [(-0.5,-1.16),(-0.32,-1.16),(-0.27,-0.55),(-0.215,0),(-0.11,0.91),(0.11,0.91),(0.215,0),(0.27,-0.55),(0.32,-1.16)]:
            a = radians(turn)+(i+f)*step
            r = radius+h*module
            points.append((r*cos(a),r*sin(a)))
    return points

def wheel(x,y,radius,teeth=12,turn=0,color="#ffad55",mark=1,offset=0):
    with move(x,y):
        background = "#111a2b"
        dark = mix(background,color,0.38)
        polygon(profile(radius,teeth,turn),color=dark,stroke=color,width=3)
        circle(0,0,radius*0.70,color=background,stroke=color,width=2)
        for i in range(6):
            a = radians(turn+i*60)
            line(0,0,radius*0.72*cos(a),radius*0.72*sin(a),color=dark,width=px(radius*0.15))
        circle(0,0,radius*0.29,color=dark,stroke=color,width=3)
        circle(0,0,radius*0.14,color=background,stroke=color,width=2)
        a = radians(turn+90+offset)
        line(0.30*radius*cos(a),0.30*radius*sin(a),0.79*radius*cos(a),0.79*radius*sin(a),color=color,width=px(radius*0.085),alpha=mark)
        circle(0.79*radius*cos(a),0.79*radius*sin(a),0.086*radius,color="ink",alpha=mark)

def draw(progress=0,input=12,output=24):
    a,b = int(input),int(output)
    h = max(a,b)+3
    view(-a*2-3,b*2+3,-h,h)
    wheel(-a,0,a,a,360*progress)
    wheel(b,0,b,b,180-180/b-360*progress*a/b,"#59dce6")
