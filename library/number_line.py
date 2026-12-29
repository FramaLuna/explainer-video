# Move a cursor along a number line from minimum to maximum. Set the tick spacing with step.
# es: Recta graduada entre mínimo y máximo. Avance ubica el cursor en una fracción del intervalo y paso separa marcas.
# sample: progress 0.7
def number_line(x,y,size,progress=0.7,minimum=-5,maximum=5,step=1):
    with move(x,y), scale(size):
        arrow(-4,0,4,0,color="ink",width=4)
        for i in range(int((maximum-minimum)/step)+1):
            v=minimum+i*step
            u=7.2*i*step/(maximum-minimum)-3.6
            line(u,-0.12,u,0.12,color="ink",width=4)
            text(u,-0.42,f"{int(v)}" if v==int(v) else f"{v:.1f}",size=38)
        p=7.2*progress-3.6
        line(-3.6,0,p,0,color="#65d5ff",width=8)
        circle(p,0,0.115,color="#ffd065",glow=12)
        text(p,0.55,f"{minimum+progress*(maximum-minimum):.1f}",size=54,color="#ffd065")

def draw(progress=0.7,minimum=-5,maximum=5,step=1):
    view(-4.25,4.25,-1.1,1.1)
    number_line(0,0,1,progress,minimum,maximum,step)
