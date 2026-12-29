import torus_knot

def draw(progress=0.7):
    camera(20,50,14,target=(0,0,0),fov=30)
    torus_knot.torus_knot(-2.3,0,0,0.72,progress)
    torus_knot.torus_knot(2.3,0,0,0.72,progress,3,4)
