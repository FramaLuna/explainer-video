class Punto:
    def __init__(self,x,y=5):
        self.x=x
        self.y=y
    def mueve(self,d):
        self.x+=d
        return self.x+self.y
def prueba():
    p=Punto(2)
    return p.mueve(4)==11 and p.x==6

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
