# Open channels in a lipid bilayer and move ions through them. Set outward to 1 to reverse the flow.
# es: Bicapa con canales. cantidad de poros, apertura y avance de 0 a 1, salida invierte el flujo, tono colorea los iones.
# sample: progress 0.4
def membrane(x=0,y=0,size=1,count=3,opening=1,progress=0.4,outward=0,tone="#ffbe55"):
    with move(x,y), scale(size):
        for i in range(int(count)):
            with move(5*(i-(count-1)/2),0):
                with group("lipids"+str(i)):
                    for j in range(4):
                        for side in [-1,1]:
                            a=side*(1.12+j*0.39)
                            for s in [-1,1]:
                                for k in [-1,1]:
                                    line(a+0.08*k,s*0.68,a+0.11*k,s*0.06,color="#488a98",width=4)
                                circle(a,s*0.78,0.179,color=radial("#adf8db","#429f9f"))
                with group("channel"+str(i)):
                    for side in [-1,1]:
                        u=side*(0.245+0.33*opening)
                        path([(0.7*side,-1.03),(u,-0.35),(u,0.35),(0.7*side,1.03)],smooth=True,width=px(0.53),color="#9384d9")
                        for s in [-1,1]:
                            circle(0.7*side,1.03*s,0.268,color="#b2a5ff")
                with group("ion"+str(i)):
                    h=(1-2*outward)*(2.45-4.9*progress)
                    circle(0,h,0.246,color=tone)
                    for d in [0,1]:
                        line(-0.13*d,h-0.13*(1-d),0.13*d,h+0.13*(1-d),width=3,color="#162036")
def draw(count=3,opening=1,progress=0.4,outward=0,tone="#ffbe55"):
    a=2.5*count+0.3
    view(-a,a,-3.2,3.2)
    membrane(0,0,1,count,opening,progress,outward,tone)