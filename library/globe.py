# Rotate a 3D globe from Natural Earth around its polar axis. One unit of progress is a full turn.
# es: Tierra 3D de Natural Earth. Giro en grados sobre el eje polar, avance equivale a una vuelta.
# sample: progress 0.7
geo = read_json("terrain.json")
def globe(x,y,z,radius,turn=0,tone="#6cddaf"):
    with move3(x,y,z), scale3(radius), rotate3(turn,[0,0,1]):
        sphere3(0,0,0,0.995,color="#2467a2")
        mesh3(geo[0],geo[1],color=tone)
def draw(progress=0.15,height=20,tone="#6cddaf"):
    camera(0,height,3.7,[0,0,0],38)
    globe(0,0,0,1,360*progress,tone)
