# Pantalla RGB ampliada. avance enciende las columnas, rojo, verde y azul regulan la intensidad de cada canal entre cero y uno.
# muestra: avance 0.7
def subpixeles(x,y,tam,avance=0.74,rojo=1,verde=0.8,azul=0.35):
    with mueve(x,y), escala(tam):
        for j in range(5):
            for i in range(9):
                u=(i-4)*1.64
                v=(j-2)*1.64
                rect(u-0.79,v-0.79,1.58,1.58,color="#283143",radio=0.12)
                for k in range(3):
                    p=u+0.48*(k-1)
                    t=tramo(9*avance,i,i+1)*[rojo,verde,azul][k]
                    c=mezcla("#11151d",["#ff4450","#49ff85","#4994ff"][k],t)
                    rect(p-0.19,v-0.68,0.38,1.36,color=c,radio=0.11,brillo=12*t)

def dibuja(avance=0.74,rojo=1,verde=0.8,azul=0.35):
    vista(-8,8,-4.4,4.4)
    subpixeles(0,0,1,avance,rojo,verde,azul)