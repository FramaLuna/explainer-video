import mundo
import ruta
def dibuja(avance=0,dias=0):
    vista(-109,-57,19,45)
    with recorta([(-109,19),(-57,19),(-57,45),(-109,45)]):
        mundo.mundo(0,0,360,"#396d71")
    for j in range(20,46,5):
        linea(-109,j,-57,j,color="#87b3c8",alfa=0.15,ancho=2)
    for i in range(-105,-56,5):
        linea(i,19,i,45,color="#87b3c8",alfa=0.15,ancho=2)
    texto(-94,39,"ESTADOS UNIDOS",tam=38,color="#95d9cb")
    texto(-66,31,"Atlántico",tam=40,color="#7499bc")
    ruta.ruta(0,0,1,[-74.15,40.68,-73.4,40,-73,36,-76.8,31,-79,26,-80.4,24.1,-82,23.7,-86,25,-92,27,-94.7,29,-95.3,29.75],avance,9)
    for x,y in [(-74.15,40.68),(-95.3,29.75)]:
        circulo(x,y,0.37,color="#ffb045",brillo=14)
    texto(-68.2,41.6,"Newark",tam=55)
    texto(-96,31.5,"Houston",tam=55)
    texto(-66.5,24,"5 días",tam=76,color="#ffb045",alfa=dias)
    texto(-66.5,21.8,"Ruta ilustrativa",tam=34,color="#97aaba")
