import truck
import port
def draw(progress=0,load=1):
    view(0,14,0,7)
    line(0,1.8,14,1.8,color="#61758a",width=4)
    with move(progress*3,1.8), scale(1.42):
        truck.truck(0,0,7,load)
        with move(0,1.5*(1-load)), opacity(1-load):
            for i in range(10):
                port.crate(0.27+i%5*0.92,0.89+int(i/5)*0.86,i)
