import gear
gold = "#ffad55"
water = "#59dce6"
lilac = "#bb98ff"

def label(x,y,s,c):
    text(x,y,s,color=c,size=42,font="bold")

def sweep(x,r,angle,c):
    pts = []
    for i in range(81):
        a = radians(90+angle*i/80)
        pts.append((x+r*cos(a),r*sin(a)))
    if abs(angle)>0.5:
        path(pts,color=c,width=7)

def draw(turns=0,gap=0,idler=0,trail=0,count=0,detail=0,lever=0,final=0,door=0,radius=0):
    k = 1+detail*0.90
    view(-10.8/k,10.8/k,-5.65/k,5.65/k)
    x = -4-2*gap+detail*2
    y = 2+2*gap+detail*2
    for i in range(-10,11):
        for j in range(-5,6):
            circle(i,j,0.018,color="#354359")
    a = 360*turns
    b = -7.5*(1-idler)+180*turns*(2*idler-1)
    if door>0:
        with opacity(door):
            t = radians(12+38*radius)
            line(-5,-2,5,-2,color="#425367",width=6,dash=16)
            line(-5,-2,10*cos(t)-5,10*sin(t)-2,color=gold,width=35)
            circle(-5,-2,0.39,color="#26334a",stroke="ink",width=5)
            label(-5,-3,("Bisagra" if language == "es" else "Hinge"),"ink")
            u,v = -5+(2+7*radius)*cos(t),-2+(2+7*radius)*sin(t)
            arrow(u+2*sin(t),v-2*cos(t),u,v,color=water,width=10)
            circle(u,v,0.16,color="ink")
        if door>=1:
            return
    with group("entrada" if language == "es" else "input"), opacity(1-door):
        gear.wheel(x,0,2,12,a,gold)
    with group("salida" if language == "es" else "output"), opacity(1-door):
        gear.wheel(y,0,4,24,b,water,1,7.5*(1-idler))
    if idler>0:
        with opacity(idler):
            gear.wheel(-2,7*(1-idler),2,12,-15-a,lilac)
    if detail>0:
        with opacity(detail):
            circle(0,0,0.67,fill=False,stroke="ink",width=3)
            line(0,0.68,0,1.65,color="ink",width=3)
            text(0,1.99,("Contacto" if language == "es" else "Contact"),size=43)
    if trail>0:
        with opacity(trail):
            sweep(x,1.24,min(360,a),gold)
            sweep(y,2.48,(b+7.5*(1-idler)),water)
    if 0<count<1:
        sweep(x,1.72,360*count,gold)
        sweep(y,3.65,-360*count,water)
    if count>0:
        with opacity(count):
            label(x,-3.45,("12 dientes" if language == "es" else "12 teeth"),gold)
            label(y,-5.07,("24 dientes" if language == "es" else "24 teeth"),water)
            if idler>0.99:
                label(-2,3.15,("12 dientes" if language == "es" else "12 teeth"),lilac)
    if final>0:
        with opacity(final):
            label(x,3.36,("1 vuelta" if language == "es" else "1 turn"),gold)
            label(y,5.09,("½ vuelta" if language == "es" else "½ turn"),water)
    if lever>0:
        with opacity(lever):
            for center,r,c in [(x,2,gold),(y,4,water)]:
                line(center,0,-2,0,color=c,width=8)
                circle(center,0,0.13,color="ink")
                rect((center-2)/2-0.78,-1.06,1.56,0.78,color="#10111b",radius=0.18)
                label((center-2)/2,-0.67,f"{r} cm",c)
            arrow(-2.1,0,-2.1,-2.1,color=gold,width=7)
            arrow(-1.9,0,-1.9,2.1,color=water,width=7)
            label(-4,3.5,("Fuerzas opuestas" if language == "es" else "Opposing forces"), "ink")
