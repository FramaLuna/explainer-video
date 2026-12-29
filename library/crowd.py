# Highlight a fraction of a crowd. Set the total count and the number of people per row.
# es: Personas por filas. Avance destaca una fracción del total, columnas controla el ancho de cada fila.
# sample: progress 0.7
def person(x,y,height,tone):
    with move(x,y), scale(height):
        circle(0,0.85,0.135,color=tone)
        rect(-0.17,0.3,0.34,0.38,color=tone,radius=0.08)
        for side in [-1,1]:
            rect(side*0.095-0.065,0,0.13,0.4,color=tone,radius=0.05)
def crowd(x,y,width,count=50,columns=10,progress=1,tone="#6bd8b3"):
    w=width/columns
    for i in range(int(count)):
        person(x+(i%columns+0.5)*w,y+int(i/columns)*w*1.12,w,mix("#374559",tone,phase(progress*count,i,i+1)))
def draw(progress=1,count=50,columns=10,tone="#6bd8b3"):
    view(0,columns,-0.3,int((count-1)/columns)*1.12+1.3)
    crowd(0,0,columns,count,columns,progress,tone)
