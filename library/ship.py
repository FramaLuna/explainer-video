# Move a cargo ship across the water. Set rows to zero for an empty deck.
# es: Carguero con filas de contenedores. Avance desplaza el casco, filas cero deja libre la cubierta.
# sample: progress 0.7
import truck
def ship(x,y,width,rows=2,tone="#ec795e"):
    with move(x,y), scale(width/12):
        polygon([(0,1.6),(12,1.6),(10.8,0),(0.6,0)],color="#467997")
        polygon([(0.45,0.4),(11.1,0.4),(10.8,0),(0.6,0)],color=tone)
        rect(0.6,1.6,1.7,1.9,color="#daedf1")
        rect(0.35,3.3,2.2,0.55,color="#9cbdce")
        for i in range(5):
            rect(0.51+0.39*i,3.47,0.27,0.22,color="#21425b")
        rect(1,3.85,0.6,0.74,color=tone)
        rect(1,4.42,0.6,0.18,color="#95afc5")
        for i in range(8):
            circle(1+i*0.58,1.07,0.09,color="#142944")
        for i in range(int(rows)):
            for j in range(4):
                truck.container(2.8+j*2.05,1.62+i*0.83,2,["#ffb34f","#66d2b1",tone][(i+j*2)%3])
def draw(progress=0.5,rows=3,tone="#ec795e"):
    view(0,16,0,8)
    rect(0,0,16,1.6,color="#194064")
    ship(progress*4,1.6,12,rows,tone)
