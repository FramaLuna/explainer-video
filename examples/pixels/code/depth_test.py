import raster

def draw(progress=0,reverse=0):
    view(-10,10,-5,5)
    a=phase(progress,0,1)
    b=phase(progress,2,3)
    if reverse>0:
        a,b=b,a
    raster.raster(-3.7,0,0.79,a,b,0,0,1,reverse,1,scan=1)
    if 1<progress<2:
        # Trace the depth comparison from the marked sample to storage.
        x=lerp(-3.7,4.7,progress-1)
        y=lerp(-0.79,-2.15,progress-1)
        rect(x-0.32,y-0.32,0.64,0.64,color="#47d4ee" if reverse else "#ff9947")
    for j in range(2):
        c="#47d4ee" if j==1 else "#ff9947"
        h=3.45-1.5*j
        t=min(1,(b if j==1 else a)*3.5)
        text(4,h,"2" if j==1 else "7",size=53,color=c)
        line(4.6,h,9,h,color="#273246",width=12)
        line(4.6,h,4.6+(1 if j==1 else 3.5)*t,h,color=c,width=12)
        circle(4.6+(1 if j==1 else 3.5)*t,h,0.14,color=c)
    line(2.95,0.85,9.5,0.85,color="#475568",width=3)
    message=("Píxel marcado" if language == "es" else "Selected pixel")
    if progress>2.28:
        message=("7 > 2    ·    se conserva" if language == "es" else "7 > 2    ·    keep") if reverse>0 else ("2 < 7    ·    se reemplaza" if language == "es" else "2 < 7    ·    replace")
    text(6.2,0.12,message,size=41)
    c="#202835"
    s="—"
    if a>0.65:
        c="#ff9947"
        s="7"
    if b>0.35:
        c="#47d4ee"
        s="2"
    rect(3.45,-3.4,2.5,2.5,color=c,radius=0.14)
    text(7.8,-2.15,s,size=120,color=c)
    text(4.7,-4,"color",size=38,color="dim")
    text(7.8,-4,("profundidad" if language == "es" else "depth"),size=38,color="dim")
