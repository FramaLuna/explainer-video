# Send values along an arc. One unit of progress launches one value. Increase duration to overlap trips.
# es: Mandá valores por un arco. Cada unidad de avance lanza uno. Alargá la duración para superponer viajes.
# sample: progress 3.6
def transit(x,y,to_x,to_y,values,progress,duration=2.5,lift=2,color="#ffbd62",size=1):
    for i,value in enumerate(values):
        u=(progress-i)/duration
        if 0<=u<1:
            a=lerp(x,to_x,u)
            b=lerp(y,to_y,u)+lift*sin(pi*u)
            rect(a-0.59*size,b-0.46*size,1.18*size,0.92*size,color=color,radius=0.2*size,glow=10)
            text(a,b,str(value),size=px(0.48*size),color="#101928",font="bold")

def draw(progress=0,duration=2.5):
    view(0,16,0,8)
    for x in [1.6,14.4]:
        rect(x-1,1.7,2,2,color="#233650",stroke="#65c7ff",width=4,radius=0.4)
    path([(1.6+12.8*i/40,2.7+3*sin(pi*i/40)) for i in range(41)],color="#56718d",width=4,dash=12)
    transit(1.6,2.7,14.4,2.7,[8,5,3,7,2,6],progress,duration,3)
