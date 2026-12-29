# Move a truck in side view. Set load from 0 to 1 to fade in the container.
# es: Camión de perfil. Avance lo desplaza y carga regula la opacidad del contenedor.
# sample: progress 0.7
def container(x,y,width,tone="#ffa942"):
    with move(x,y), scale(width/5):
        rect(0,0,5,2,color=tone)
        for i in range(15):
            rect(0.19+i*0.32,0.14,0.11,1.72,color="#23182b",alpha=0.23)
        for i in [0,4.84]:
            for j in [0,1.84]:
                rect(i,j,0.16,0.16,color="#ffe2a9")
def wheel(x,y,r):
    circle(x,y,r,color="#101826",stroke="#7f99af",width=2)
    circle(x,y,r*0.5,color="#b5ced9")
    circle(x,y,r*0.23,color="#35465a")
def truck(x,y,width,load=1,tone="#ffa942"):
    with move(x,y), scale(width/7):
        rect(0,0.48,6.95,0.35,color="#7795ad")
        polygon([(5.2,0.8),(5.2,2.62),(6.35,2.62),(6.9,1.57),(6.9,0.8)],color="#dfedf0")
        polygon([(5.52,1.63),(5.52,2.41),(6.22,2.41),(6.65,1.63)],color="#275171")
        rect(6.68,1,0.22,0.19,color="#ffd565")
        for u in [0.6,1.56,4.72,6.25]:
            wheel(u,0.44,0.44)
        if load>0:
            with opacity(load):
                container(0,0.83,5,tone)
def draw(progress=0.5,load=1,tone="#ffa942"):
    view(0,14,0,7)
    line(0,1.8,14,1.8,color="#61758a",width=4)
    truck(progress*4,1.8,10,load,tone)
