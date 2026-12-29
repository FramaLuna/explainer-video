# Rotate a cutaway of an enveloped virus. Set the number and color of surface spikes.
# es: Virus envuelto en corte. espiculas cuenta las proteínas de superficie, avance gira el conjunto, tono colorea las espículas.
# sample: progress 0.7
def virion(x=0,y=0,size=1,progress=0.7,spikes=19,tone="#ff9778"):
    with move(x,y), scale(size), rotate(90*progress):
        with group("envelope"):
            circle(0,0,2.56,color=radial("#502952","#20304b"),stroke="#75cbca",width=9)
            for i in range(60):
                circle(2.39*cos(i*pi/30),2.39*sin(i*pi/30),0.092,color="#4d8b95")
        with group("genome"):
            path([((1.55+0.31*sin(i*0.53))*cos(i*0.059),(1.55+0.31*sin(i*0.53))*sin(i*0.059)) for i in range(101)],color="#e8b3fe",width=7)
            path([(0.83*cos(i*0.12),0.76*sin(i*0.32)) for i in range(44)],color="#e8b3fe",width=7)
        for i in range(int(spikes)):
            with rotate(360*i/spikes):
                line(0,2.53,0,3.13,color=tone,width=9)
                for j in [-1,0,1]:
                    circle(j*0.18,3.23-abs(j)*0.09,0.15,color=tone)
def draw(progress=0.7,spikes=19,tone="#ff9778"):
    view(-3.8,3.8,-3.8,3.8)
    virion(0,0,1,progress,spikes,tone)