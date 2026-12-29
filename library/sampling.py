# Sample a continuous wave at evenly spaced points. Set the sample count and the number of visible cycles.
# es: Onda continua y muestras discretas. avance recorre el intervalo, cantidad fija los puntos y ciclos la frecuencia visible.
# sample: progress 0.7
def sampling(x,y,size,progress=0.75,count=16,cycles=2.5):
    with move(x,y), scale(size):
        for i in range(-3,4):
            line(-7,i,7,i,color="#435267" if i==0 else "#242d3d",width=3)
        for i in range(200):
            u=i/200
            v=(i+1)/200
            line(-7+14*u,2.7*sin(2*pi*cycles*u),-7+14*v,2.7*sin(2*pi*cycles*v),color="#47d4ee",width=5)
        n=max(1,int(count))
        for i in range(n+1):
            u=i/n
            if u<=progress:
                h=2.7*sin(2*pi*cycles*u)
                p=-7+14*u
                line(p,0,p,h,color="#ff9947",width=5)
                circle(p,h,0.125,color="#ffb666",glow=12)
        line(-7+14*progress,-3.4,-7+14*progress,3.4,color="ink",width=3)

def draw(progress=0.75,count=16,cycles=2.5):
    view(-8,8,-4,4)
    sampling(0,0,1,progress,count,cycles)