def draw(angle=0, height=55):
    camera(-90, height, 18, target=(0,0,0), fov=27)
    torus3(0,0,0,3.3,0.045,color="#61cffa")
    a=radians(angle)
    x,y=3.3*cos(a),3.3*sin(a)
    tube3([(0,0,0),(x,y,0)],0.035,color="#61cffa")
    sphere3(0,0,0,0.09,color="ink")
    sphere3(x,y,0,0.17,color="#ffbb4d",emit=0.6)
