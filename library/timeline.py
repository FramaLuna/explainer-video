# Plot years to scale in ascending order and slide a cursor from the first to the last.
# es: Línea de tiempo con años ordenados a escala y cursor de avance entre los extremos.
# sample: progress 0.7
def timeline(x,y,width,dates,progress=1,tone="#ffbb54"):
    line(x,y,x+width,y,color="#35465b",width=6)
    line(x,y,x+width*progress,y,color=tone,width=7)
    for i in range(len(dates)):
        t=(dates[i]-dates[0])/(dates[-1]-dates[0])
        u=x+t*width
        c=tone if t<=progress else "#8395ae"
        h=width*0.09*(1-2*(i%2))
        line(u,y,u,y+h*0.65,color=c,width=3)
        circle(u,y,width*0.012,color=c)
        text(u,y+h,str(int(dates[i])),size=px(width*0.045),color=c)
    circle(x+width*progress,y,width*0.016,color="ink",glow=12)
def draw(progress=1,dates=[1810,1816,1820,1826,1835,1853]):
    view(0,16,0,8)
    timeline(1.5,4,13,dates,progress)
