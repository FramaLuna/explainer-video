# Light up the land on an equirectangular world map from Natural Earth. Set the land color with tone.
# es: Planisferio equidistante cilíndrico de Natural Earth. Avance enciende la tierra, tono fija su color.
# sample: progress 0.7
coast = read_json("coasts.json")
def world(x,y,width,tone="#65c9af",progress=1):
    ink = mix("#29485b",tone,progress)
    with move(x,y), scale(width/360):
        for island in coast:
            polygon(island,color=ink)
def draw(progress=1,tone="#65c9af"):
    view(-190,190,-95,95)
    for i in range(-180,181,30):
        line(i,-90,i,90,color="#263447")
    for j in range(-90,91,30):
        line(-180,j,180,j,color="#263447")
    world(0,0,360,tone,progress)
