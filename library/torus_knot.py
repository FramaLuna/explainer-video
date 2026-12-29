# Trace a torus knot with coprime winding numbers p and q. Set the tube radius with thickness and the camera angle in degrees.
# es: Nudo tórico. Avance recorre la curva, p y q son vueltas enteras coprimas, grosor es el radio del tubo y giro orienta la cámara en grados.
# sample: progress 0.7
def torus_knot(x,y,z,size,progress=0.7,p=2,q=3,thickness=0.11):
    progress=phase(progress,0,1)
    pts=[]
    n=240
    for i in range(n+1):
        a=2*pi*i/n
        r=size*(2+0.86*cos(q*a))
        pts.append((x+r*cos(p*a),y+r*sin(p*a),z+size*0.86*sin(q*a)))
    # Draw each segment once to avoid overlapping surfaces.
    a=2*pi*progress
    r=size*(2+0.86*cos(q*a))
    end=(x+r*cos(p*a),y+r*sin(p*a),z+size*0.86*sin(q*a))
    j=int(n*progress)
    if j<n:
        tube3([end]+pts[j+1:],size*thickness,color="#52b9e2")
    if j>0:
        tube3(pts[:j]+[end],size*thickness,color="#fb8fba")
    sphere3(end[0],end[1],end[2],size*0.20,color="#ffd065",emit=0.5)

def draw(progress=0.7,p=2,q=3,thickness=0.11,turn=35):
    camera(turn,59,13,target=(0,0,0),fov=29)
    torus_knot(0,0,0,1,progress,p,q,thickness)
