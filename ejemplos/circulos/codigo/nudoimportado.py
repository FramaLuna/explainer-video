import nudotorico

def dibuja(avance=0.7):
    camara(20,50,14,mira=(0,0,0),abertura=30)
    nudotorico.nudotorico(-2.3,0,0,0.72,avance)
    nudotorico.nudotorico(2.3,0,0,0.72,avance,3,4)