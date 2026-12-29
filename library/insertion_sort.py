# Sort bars by insertion as progress runs from 0 to 1. Supply positive heights in values.
# es: Ordenamiento por inserción. avance de 0 a 1 desplaza las barras, valores es la lista de alturas positivas.
# sample: progress 0.7
def insertion_sort(x,y,size,progress=0.62,values=[6,2,8,4,1,7,3,5]):
    with move(x,y), scale(size):
        n=len(values)
        if n<1:
            return
        w=14/n
        h=5.6/max(1,max(values))
        step=min(n-1,int(progress*(n-1)))
        t=progress*(n-1)-step
        line(-7,-3,7,-3,color="#526582",width=4)
        for i in range(n):
            pos=i
            next_pos=i
            if i<=step+1:
                pos=0
                next_pos=0
                for j in range(min(n,step+2)):
                    if values[j]<values[i] or (values[j] == values[i] and j<i):
                        next_pos+=1
                        if j<=step:
                            pos+=1
                if i==step+1:
                    pos=i
            height=values[i]*h
            u=-7+w*(pos+(next_pos-pos)*smooth(t)+0.5)
            v=-3
            c="#47d4ee" if i<=step else "#394960"
            if i==step+1:
                v+=0.48*sin(pi*t)
                c="#ff9947"
            rect(u-w*0.39,v,w*0.78,height,color=c,radius=0.09)
            if i==step+1:
                text(u,-3.48,str(int(values[i])),size=40,color=c)
            else:
                text(u,v+height+0.38,str(int(values[i])),size=40)

def draw(progress=0.62,values=[6,2,8,4,1,7,3,5]):
    view(-8,8,-4,4)
    insertion_sort(0,0,1,progress,values)