import barco
import camion
def dibuja(cuenta=0,petroleo=0):
    vista(0,24,0,12)
    rect(0,0,24,1.2,color="#1c4967")
    barco.barco(2,1.2,20,0)
    rect(4.1,1.95,15.7,0.88,color="#142539",alfa=petroleo)
    texto(12,2.38,"PETRÓLEO",tam=42,alfa=petroleo)
    for i in range(58):
        with opacidad(tramo(cuenta,i,i+1)):
            camion.contenedor(7+i%12*1.15,4.1+int(i/12)*0.61,1.08)
    texto(13.6,9.4,str(int(cuenta)),tam=145,color="#ffb047")
    texto(13.6,8,"contenedores",tam=48)
    if cuenta>=58:
        texto(13.6,11.1,"35 pies cada uno",tam=42,color="#abcedc",alfa=1-petroleo)
