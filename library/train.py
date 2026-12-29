# Move a freight train along the track. Set the number of cars and the container color.
# es: Tren de carga con número de vagones, avance sobre el riel y tono de los contenedores.
# sample: progress 0.7
import truck
def train(x,y,width,cars=3,tone="#ffb047"):
    with move(x,y), scale(width/(5.5*cars+4)):
        for i in range(int(cars)):
            truck.container(i*5.5,1,5,tone)
        u=cars*5.5
        rect(0,0.56,u+4,0.44,color="#94aebb")
        rect(u,1,4,1.5,color="#58c5ab")
        rect(u+2,2,2,1.5,color="#58c5ab")
        rect(u+2.23,2.54,1.58,0.77,color="#254258")
        for i in range(int(cars)+1):
            for j in [0.7,3.3]:
                truck.wheel(i*5.5+j,0.4,0.4)
def draw(progress=0.5,cars=2,tone="#ffb047"):
    view(0,20,0,10)
    line(0,3,20,3,color="#94aebb",width=6)
    train(progress*4,3,16,int(cars),tone)
