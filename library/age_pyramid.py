# Grow a population pyramid from two series ordered by increasing age. Set the years per band with step.
# es: Pirámide de población. Series por edad ascendente, años por franja y avance del crecimiento.
# sample: progress 0.7
def age_pyramid(x,y,width,left,right,step=10,progress=1):
    largest=1
    for i in range(len(left)):
        largest=max(largest,max(left[i],right[i]))
    h=width*0.58/len(left)
    for i in range(len(left)):
        a=width*0.43*left[i]*progress/largest
        b=width*0.43*right[i]*progress/largest
        v=y+i*h
        rect(x-width*0.055-a,v,a,h*0.84,color="#59bfe2")
        rect(x+width*0.055,v,b,h*0.84,color="#f48e72")
        label=str(int(i*step))+"+" if i==len(left)-1 else str(int(i*step))+"–"+str(int((i+1)*step-1))
        text(x,v+h*0.42,label,size=px(h*0.44))
def draw(progress=1,left=[60,72,64,49,44,38,26,13,4],right=[57,70,63,51,46,41,33,21,9],step=10):
    view(-8,8,0,9)
    age_pyramid(0,0.45,14,left,right,step,progress)
