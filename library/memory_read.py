# Read a memory bit by selecting a row, activating a column and sending the bit to the output. Indices start at zero.
# es: Lectura de memoria por fila y columna desde cero. avance selecciona la fila, activa una columna y transporta el bit a la salida.
# sample: progress 0.7
def memory_read(x,y,size,progress=0.7,row=2,column=5):
    with move(x,y), scale(size):
        f=max(0,min(4,int(row)))
        c=max(0,min(7,int(column)))
        u=c*1.32-6.35
        v=3-f*1.25
        for i in range(8):
            p=i*1.32-6.35
            line(p,-3.3,p,3.55,color="#394960",width=5)
        line(-6.35,-3.3,6.2,-3.3,color="#394960",width=5)
        for j in range(5):
            q=3-j*1.25
            line(-7.3,q,3.7,q,color="#394960",width=5)
            for i in range(8):
                p=i*1.32-6.35
                bit=(i*i+3*i*j+5*j+1)%7<3
                tone="#33435c"
                if j==f and progress*4>(i+1)/8:
                    tone="#226c83"
                    if i==c and progress>0.25:
                        tone="#c56834"
                rect(p-0.51,q-0.46,1.02,0.92,color=tone,radius=0.13)
                text(p,q,"1" if bit else "0",size=42)
        if progress>0.25:
            r=v+(-3.3-v)*phase(progress,0.25,0.53)
            u+=0.66
            s=u+(6.2-u)*phase(progress,0.53,1)
            line(u-0.15,v,u,v,color='#ff9947',width=6)
            line(u,v,u,r,color="#ff9947",width=6)
            line(u,r,s,r,color="#ff9947",width=6)
            circle(s,r,0.21,color='#ff9947',glow=15)
            if progress<0.53:
                return
            circle(s,r,0.52,color='#ff9947',glow=15)
            text(s,r,"1" if (c*c+3*c*f+5*f+1)%7<3 else "0",size=44,color="#111828")

def draw(progress=0.7,row=2,column=5):
    view(-8,8,-4.2,4.2)
    memory_read(0,0,1,progress,row,column)