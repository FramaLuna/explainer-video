# Reveal the binomial distribution from left to right for 1 to 50 independent trials with the same probability of success.
# es: Distribución binomial exacta. De 1 a 50 ensayos independientes con probabilidad exito, avance despliega las barras de izquierda a derecha.
# sample: progress 0.7
def binomial(x,y,size,progress=0.7,trials=16,success=0.5):
    with move(x,y), scale(size):
        n=min(50,max(1,int(trials)))
        p=max(0,min(1,success))
        prob=[1]
        for j in range(n):
            left=prob+[0]
            right=[0]+prob
            prob=[(1-p)*left[i]+p*right[i] for i in range(j+2)]
        peak=0
        for value in prob:
            peak=max(peak,value)
        w=7.2/(n+1)
        for i in range(n+1):
            u=(i-n/2)*w
            h=3.1*prob[i]/peak*phase(progress*(n+3),i,i+3)
            if h>0:
                rect(u-w*0.45,0,w*0.9,h,color=mix("#3884dc","#5ae3c7",prob[i]/peak))
            if i%max(1,int((n+9)/10)) == 0:
                text(u,-0.26,f"{i}",size=34)
        line(-3.75,0,3.75,0,color="ink",width=3)
        u=(n*p-n/2)*w
        line(u,0,u,3.34,color="#ffd065",width=4)
        text(u,3.62,f"media  {n*p:.1f}" if language == "es" else f"mean  {n*p:.1f}",color="#ffd065",size=40)

def draw(progress=0.7,trials=16,success=0.5):
    view(-4.5,4.5,-0.6,4.1)
    binomial(0,0,1,progress,trials,success)
