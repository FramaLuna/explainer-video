# Pull apart the layers of a four-core processor and its cache banks. Select a core from 0 to 3 and rotate the camera.
# es: Procesador esquemático con cuatro núcleos y bancos de caché. avance separa las capas, activo elige núcleo de 0 a 3 y giro rota la cámara.
# sample: progress 0.7
def cpu(x,y,z,size,progress=0.6,active=2):
    with move3(x,y,z), scale3(size):
        box3(0,0,-0.38,9,7,0.53,color="#1a766c")
        for i in range(16):
            for side in [-1,1]:
                box3((i-7.5)*0.53,side*3.2,-0.08,0.25,0.39,0.09,color="#ffc364")
        box3(0,0,0,7.8,5.6,0.27,color="#304058")
        for i in range(4):
            u=1.86*(2*(i%2)-1)
            v=1.32*(-1 if i<2 else 1)
            c="#ff9947" if i==int(active) else "#42c6e9"
            h=0.39+progress*1.5
            box3(u,v,h,3.43,2.35,0.46,color=c)
            for j in range(4):
                box3(u-0.7+1.22*(j%2),v-0.48+(0.96 if j>1 else 0),h+0.25,1.1,0.82,0.08,color="#273959")
            for j in range(7):
                box3(u+1.24,v+(j-3)*0.28,h+0.26,0.54,0.2,0.1,color="#b9f5eb")
            for j in range(6):
                box3(u+(j-2.5)*0.54,v,0.18,0.42,2.17,0.08,color="#36b889")

def draw(progress=0.6,active=2,turn=32):
    camera(turn,42,19,(0,0,0.5),32)
    cpu(0,0,0,1,progress,active)