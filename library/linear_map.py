# Transform a Cartesian grid from the identity to a matrix [a,b,c,d] in row order. Set divisions per unit.
# es: Plano cartesiano. Avance interpola desde la identidad hasta la matriz [a,b,c,d] por filas. Divisiones por unidad.
# sample: progress 0.7
def linear_map(x,y,size,progress=0.7,matrix=[1,0.8,-0.4,1],divisions=3):
    with move(x,y), scale(size):
        a,b,c,d=matrix
        a,b,c,d=1+progress*(a-1),progress*b,progress*c,1+progress*(d-1)
        n=max(1,int(divisions))
        for i in range(-n*2,n*2+1):
            t=i/n
            col="#516882" if i!=0 else "#ddeaff"
            w=2 if i!=0 else 4
            line(a*t-2*b,c*t-2*d,a*t+2*b,c*t+2*d,color=col,width=w)
            line(b*t-2*a,d*t-2*c,b*t+2*a,d*t+2*c,color=col,width=w)
        polygon([(0,0),(a,c),(a+b,c+d),(b,d)],color="#ffd065",alpha=0.25)
        arrow(0,0,a,c,color="#63dcff",width=8)
        arrow(0,0,b,d,color="#ff83ad",width=8)

def draw(progress=0.7,matrix=[1,0.8,-0.4,1],divisions=3):
    view(-5.4,5.4,-3.1,3.1)
    linear_map(0,0,1,progress,matrix,divisions)
