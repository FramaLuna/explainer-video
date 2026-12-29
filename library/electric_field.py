# Trace the field of two point charges. Set the signed charges on the left and right and the grid density.
# es: Campo eléctrico de dos cargas. Centro, semidistancia, cargas izquierda y derecha con signo, densidad de la grilla y avance del trazado.
# sample: progress 0.7
def electric_field(x,y,radius,left=1,right=-1,density=5,progress=1):
    n = int(density)
    with move(x,y):
        for i in range(-2*n,2*n+1):
            for j in range(-n,n+1):
                u,v = i/n,j/n
                if (abs(u)-1)**2+v*v<0.05:
                    continue
                a,b = 0,0
                for side,q in [(-1,left),(1,right)]:
                    f = q/((u-side)**2+v*v)**1.5
                    a += (u-side)*f
                    b += v*f
                m = sqrt(a*a+b*b)
                if m>0.0001:
                    k = 0.39*radius*progress/(n*m)
                    arrow(u*radius-k*a,v*radius-k*b,u*radius+k*a,v*radius+k*b,color=mix("#627d9a","#adf4ee",min(1,m*0.45)),width=3,tip=10)
        for side,q in [(-1,left),(1,right)]:
            if q!=0:
                c = "#ffa95a" if q>0 else "#64c9ff"
                circle(side*radius,0,0.16*radius,color=c)
                text(side*radius,0,"+" if q>0 else "−",color="#111928",size=max(21,px(0.25*radius)))

def draw(progress=1,left=1,right=-1,density=5):
    view(-2.25,2.25,-1.24,1.24)
    electric_field(0,0,1,left,right,density,progress)
