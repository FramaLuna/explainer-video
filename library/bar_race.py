# Race bars from start to end values. Supply category names separated by commas.
# es: Carrera de barras. Valores iniciales y finales por categoría, nombres separados por coma y avance interpolado.
# sample: progress 0.7
def bar_race(x,y,width,start,end,names,progress=1):
    largest=1
    for n in start:
        largest=max(largest,n)
    for n in end:
        largest=max(largest,n)
    vals=[lerp(start[i],end[i],progress) for i in range(len(start))]
    h=width*0.48/len(vals)
    for i in range(len(vals)):
        row=0
        for j in range(len(vals)):
            if i!=j:
                d=start[j]-start[i]
                e=end[j]-end[i]
                if d==0:
                    d=0.001*(i-j)
                if e==0:
                    e=0.001*(i-j)
                if d*e<0:
                    crossing=d/(d-e)
                    t=smooth(phase(progress,max(0,crossing-0.07),min(1,crossing+0.07)))
                    row+=t if e>0 else 1-t
                elif d>0:
                    row+=1
        v=y+(len(vals)-row-0.5)*h
        w=width*0.68*vals[i]/largest
        tone=["#62cfb7","#ef946e","#78b3fa","#c194f9","#efc961"][i%5]
        rect(x+width*0.19,v-h*0.31,w,h*0.62,color=tone)
        text(x+width*0.08,v,names[i],size=px(h*0.36),color=tone)
        text(x+width*0.93,v,str(int(vals[i])),size=px(h*0.4))
def draw(progress=1,start=[50,35,28,10],end=[67,91,35,78],names=""):
    if names == "":
        names = "Sur,Norte,Este,Oeste" if language == "es" else "South,North,East,West"
    view(0,16,0,8)
    labels=[]
    word=""
    for i in range(len(names)):
        if names[i] == ",":
            labels.append(word)
            word=""
        else:
            word+=names[i]
    labels.append(word)
    bar_race(0.5,0.4,15,start,end,labels,progress)
