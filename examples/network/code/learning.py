# One linear neuron, one training pair (1,3), squared error.
def train(rate):
    weights = [1]
    for i in range(4):
        w = weights[-1]
        slope = 2*(w-3)
        weights.append(w-rate*slope)
    return weights

runs = [train(0.25), train(1.1)]

def curve_point(w):
    return (10.8+2.1*(w-3),3.3+0.68*(w-3)**2)

def draw(step=0,large=0,intro=1):
    view(0,32,0,18)
    es = language == "es"
    weights = runs[int(large)]
    j = min(3,int(step))
    u = step-j
    a,b = weights[j],weights[j+1]
    w = lerp(a,b,u)
    error = (w-3)**2
    tone = "alert" if large else "secondary"
    text(10.8,16.6,"Error" if es else "Loss",size=56,font="bold")
    for y in [0,4,9,16]:
        h = 3.3+0.68*y
        line(1.2,h,20.5,h,color="#292531",width=3)
        text(0.8,h,str(y),align="right",size=33,color="dim")
    for v in [-1,1,3,5,7]:
        x = curve_point(v)[0]
        text(x,2.55,str(v),size=42,color="ink" if v==3 else "dim")
    text(10.8,0.76,"Peso" if es else "Weight",size=44)
    pts = [curve_point(3+(i-90)/20) for i in range(181)]
    path(pts,color="#73658e",width=9,trace=phase(intro,0,0.62))
    if intro<1:
        # Test the weights along the curve, then measure the initial gap.
        v=3+9*(phase(intro,0,0.62)-0.5)
        sx,sy=curve_point(v)
        if intro<0.62:
            line(sx,3.3,sx,sy,color="#73658e",width=5)
            circle(sx,sy,0.23,color="ink")
        else:
            height=2.72*phase(intro,0.62,1)
            rect(6.6,3.3,4.2,height,color="accent",alpha=0.35)
            line(6.6,3.3+height,10.8,3.3+height,color="accent",width=7)
    x,y = curve_point(w)
    # Project the prediction and the squared error onto their axes.
    rect(min(x,10.8),3.11,abs(x-10.8),0.38,color="accent",radius=0.15)
    line(x,3.3,x,y,color=tone,width=9)
    line(1.2,y,x,y,color=tone,width=4,dash=12)
    for k in range(j+1):
        px0,py0 = curve_point(weights[k])
        circle(px0,py0,0.16,color="dim")
    if intro>=1:
        x0 = curve_point(a)[0]
        x1 = curve_point(b)[0]
        path([curve_point(lerp(a,b,i/50)) for i in range(51)],trace=u,color=tone,width=12)
        arrow(x0,1.75,lerp(x0,x1,u),1.75,color="accent",width=7)
    circle(x,y,0.4,color=tone)
    circle(10.8,3.3,0.15,color="ink")
    text(22,16.55,("Paso " if es else "Step ")+str(int(step))+" / 4",size=45,align="left",font="bold")
    text(22,14.75,"1 × "+f"{w:.2f}",size=73,align="left",color="accent",font="mono")
    text(22,12.9,("Objetivo   3" if es else "Target   3"),size=46,align="left")
    if step<4: text(22,11.75,("Pendiente inicial   " if es else "Starting slope   ")+f"{2*(a-3):.2f}",size=38,align="left",color="accent")
    text(22,10.5,("Error al cuadrado" if es else "Squared error"),align="left",color="dim",size=39)
    text(22,8.65,f"{error:.3f}",align="left",size=94,color=tone,font="bold")
    for i,v in enumerate(weights):
        if step<i: break
        h=5.95-i*0.77
        rect(22,h,8.65*(v-3)**2/18,0.5,color=tone,radius=0.1)
    text(22,1.15,("Tasa   " if es else "Rate   ")+("1.10" if large else "0.25"),align="left",size=42,color=tone)
