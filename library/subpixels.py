# Light up columns on a magnified RGB screen. Set each channel intensity from 0 to 1.
# es: Pantalla RGB ampliada. avance enciende las columnas, rojo, verde y azul regulan la intensidad de cada canal entre cero y uno.
# sample: progress 0.7
def subpixels(x,y,size,progress=0.74,red=1,green=0.8,blue=0.35):
    with move(x,y), scale(size):
        for j in range(5):
            for i in range(9):
                u=(i-4)*1.64
                v=(j-2)*1.64
                rect(u-0.79,v-0.79,1.58,1.58,color="#283143",radius=0.12)
                for k in range(3):
                    p=u+0.48*(k-1)
                    t=phase(9*progress,i,i+1)*[red,green,blue][k]
                    c=mix("#11151d",["#ff4450","#49ff85","#4994ff"][k],t)
                    rect(p-0.19,v-0.68,0.38,1.36,color=c,radius=0.11,glow=12*t)

def draw(progress=0.74,red=1,green=0.8,blue=0.35):
    view(-8,8,-4.4,4.4)
    subpixels(0,0,1,progress,red,green,blue)