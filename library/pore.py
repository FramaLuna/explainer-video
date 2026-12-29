# Open a 3D ion channel in cross section and move an ion inward. Set the camera angles in degrees.
# es: Canal iónico 3D en corte. apertura de 0 a 1, avance del ion hacia adentro de 0 a 1, giro y altura en grados.
# sample: progress 0.34
def pore(x=0,y=0,z=0,size=1,opening=1,progress=0.34,tone="#ffbe55"):
    with move3(x,y,z), scale3(size):
        for side in [-1,1]:
            for i in range(6):
                u=side*(1.68+i*0.64)
                cylinder3(u,0,0,0.14,1.54,color="#336378")
                for s in [-1,1]:
                    sphere3(u,0,s*0.78,0.304,color="#62cabc")
            with group("channel"):
                for j in range(2):
                    u=side*(0.49+0.39*opening)
                    tube3([(side*1.02,j*0.61,-1.15),(u,j*0.61,-0.23),(u,j*0.61,0.23),(side*1.02,j*0.61,1.15)],0.46,color="#7877ca")
                    for s in [-1,1]:
                        sphere3(side*1.02,j*0.61,s*1.15,0.46,color="#a49df6")
        with group("ion"):
            sphere3(0,0.15,2.64-5.28*progress,0.32,color=tone)
def draw(opening=1,progress=0.34,turn=0,height=14,tone="#ffbe55"):
    camera(turn,height,11,target=(0,0,0),fov=34)
    pore(0,0,0,1,opening,progress,tone)