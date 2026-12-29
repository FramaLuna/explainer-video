# Move the image plane inside a camera frustum. Set the vertical field of view and the viewing angle in degrees.
# es: Cámara y pirámide de visión. avance desplaza el plano de imagen, abertura es el ángulo vertical en grados y giro el punto de vista exterior.
# sample: progress 0.7
def frustum(x,y,z,size,progress=0.7,fov=40):
    with move3(x,y,z), scale3(size):
        box3(0,-5.3,0,2,1.5,1.45,color="#506480")
        box3(0,-5.25,0.89,0.94,0.77,0.38,color="#8799b1")
        tube3([(0,-4.7,0),(0,-4,0)],0.58,color="#253b55")
        tube3([(0,-4.14,0),(0,-3.99,0)],0.49,color="#48cfeb",emit=0.4)
        for d in [8,1+6*progress]:
            h=d*tan(radians(fov/2))
            w=h*1.55
            points=[(u*w,d-4,v*h) for u,v in [(-1,-1),(1,-1),(1,1),(-1,1)]]
            c="#47d4ee" if d==8 else "#ffae54"
            for i in range(4):
                tube3([points[i],points[(i+1)%4]],0.045,color=c,emit=0.6)
                if d==8:
                    tube3([(0,-4,0),points[i]],0.024,color="#90b3ce")
            if d<8:
                for k in [-0.33,0.33]:
                    tube3([(k*w,d-4,-h),(k*w,d-4,h)],0.018,color=c)
                    tube3([(-w,d-4,k*h),(w,d-4,k*h)],0.018,color=c)

def draw(progress=0.7,fov=40,turn=62):
    camera(turn,24,23,(0,0,0),29)
    frustum(0,0,0,1,progress,fov)