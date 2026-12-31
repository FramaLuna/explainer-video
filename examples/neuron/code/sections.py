import membrane
gold="#ffbd54"
blue="#64c9ff"
def draw(stage=0,block=0,labels=1):
    view(-8,8,-4,4)
    for i in range(3):
        x=5*(i-1)
        t=stage-i*1.2
        if block and i>0:
            t=0
        outflow=phase(t,1.15,1.42)
        inflow=phase(t,0,0.28)-phase(t,1,1.15)
        active=phase(t,0.12,0.95)-phase(t,1.25,2.38)
        with group("region"+str(i)):
            rect(x-2.5,-3.12,5,3.12,color=mix("#142739","#755028",active))
            # Length shows the local voltage rise and recovery.
            rect(x-2.1,-2.45,4.2*active,0.48,color=gold)
            membrane.membrane(x,0,1,1,inflow,phase(t,0.28,0.93),0,gold)
            for k in range(5):
                a=x-1.85+k*0.93
                text(a,-1.68,"+" if active>0.42 else "−",size=39,color=gold if active>0.42 else blue)
            if t>1:
                with opacity(phase(t,1,1.16)):
                    rect(x+1,-1.04,1.18,2.08,color="#142739")
                    for side in [-1,1]:
                        line(x+1.59+side*(0.12+0.27*(outflow-phase(t,2.1,2.35))),-1.04,x+1.59+side*(0.12+0.27*(outflow-phase(t,2.1,2.35))),1.04,color="#58a9cc",width=px(0.26))
                    h=-2.44+4.88*phase(t,1.42,2.08)
                    circle(x+1.59,h,0.22,color=blue)
                    text(x+1.59,h,"+",size=35,color="#102035")
            if block and i==1:
                rect(x-0.88,1.28,1.76,0.23,color="#f1798a")
            with opacity(labels):
                text(x,3.36,[("Primer tramo" if language == "es" else "First section"),("Segundo tramo" if language == "es" else "Second section"),("Tercer tramo" if language == "es" else "Third section")][i],size=38,color="#c5cbd9")
            if t>=1 and t<2.38:
                text(x,-3.58,("En recuperación" if language == "es" else "Recovering"),size=35,color=blue)
            elif active>0.33:
                text(x,-3.58,("Activo" if language == "es" else "Active"),size=36,color=gold)
            else:
                text(x,-3.58,("En reposo" if language == "es" else "At rest"),size=35,color="#acc1c9")
    for i in range(2):
        t=stage-i*1.2
        x=5*(i-1)
        if (not block or i==0) and t>0.74 and t<1.58:
            # Show the spread of charge along the inside of the membrane.
            u = phase(t,0.74,1.58)
            for j in range(3):
                rect(x+0.18+4.1*u-j*0.46,-1.32,0.32,0.20,color=gold,radius=0.06)
            arrow(x+0.48,-2.91,x+0.92+3.38*phase(t,0.74,1.24),-2.91,color=gold,width=6,alpha=1-phase(t,1.35,1.58))
