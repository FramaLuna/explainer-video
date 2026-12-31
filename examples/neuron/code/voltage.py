import membrane
def draw(stage=0,threshold=0,stimulus=0):
    view(-8,8,-4,4)
    gold="#ffbd54"
    blue="#64c9ff"
    def level(t):
        return -1.72+0.69*phase(t,0,1)+3.18*smooth(phase(t,1,2))-4.31*smooth(phase(t,2,3.6))+0.44*smooth(phase(t,3.6,4.5))
    rect(-7.6,-3.1,7.5,3.1,color="#162739")
    text(-3.85,3.46,("Exterior" if language == "es" else "Outside"),size=38,color="#afc4cd")
    text(-3.85,-3.53,("Interior" if language == "es" else "Inside"),size=38,color="#afc4cd")
    for i in range(2):
        x=-5.72+i*3.75
        t= stage-1.01-i*0.99
        color=blue if i else gold
        opening=phase(t,0,0.23)-phase(t,0.91+i*0.52,1.08+i*0.66)
        membrane.membrane(x,0,0.75,1,opening,phase(t,0.23,0.9+i*0.49),i,color)
        text(x,2.63,("Potasio" if language == "es" else "Potassium") if i else ("Sodio" if language == "es" else "Sodium"),size=39,color=color)
        for j in range(4):
            circle(x-1.13+j*0.75,(1-2*i)*(1.23+0.1*sin(time+j)),0.103,color=color,alpha=0.75)
    text(4.1,3.45,("Voltaje de la membrana" if language == "es" else "Membrane voltage"),size=42)
    line(0.95,-2.91,7.6,-2.91,color="#64768a",width=3)
    line(0.95,-2.91,0.95,2.76,color="#64768a",width=3)
    text(6.78,-3.43,("Tiempo" if language == "es" else "Time"),size=34,color="#a8bacc")
    text(0.51,1.97,"+",size=41,color=gold)
    text(0.51,-1.72,"−",size=41,color=blue)
    # Shade the gap between resting potential and threshold.
    rect(1,-1.72,6.5*threshold,0.69,color="#ff978b",alpha=0.2)
    line(1,-1.03,1+6.5*threshold,-1.03,color="#ff978b",width=4,dash=10)
    if threshold<1:
        line(1+6.5*threshold,-1.72,1+6.5*threshold,-1.03,color="#ff978b",width=7)
    with opacity(threshold):
        text(6.92,-0.56,("Umbral" if language == "es" else "Threshold"),size=36,color="#ff978b")
    # Project the moving voltage onto both axes.
    y=level(stage)+stimulus*0.45
    x=1.25+1.36*stage
    rect(1.03,min(y,-1.72),x-1.03,abs(y+1.72),color=gold if stage<2 else blue,alpha=0.2)
    line(0.95,y,x,y,color="#97c4d7",width=3,dash=9)
    line(x,-2.91,x,y,color="#97c4d7",width=3,dash=9)
    circle(x,y,0.136,color=gold if stage<2 else blue)
    for i in range(90):
        a=i/20
        b=min(stage,a+0.05)
        if b>a:
            line(1.25+1.36*a,level(a),1.25+1.36*b,level(b),color=gold if a<2 else blue,width=7)
