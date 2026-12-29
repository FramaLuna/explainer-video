# Open a cutaway of a rocky planet. Set the rotation in degrees and layer radii as increasing fractions of the total radius.
# es: Planeta rocoso con corte radial. avance abre la sección, giro rota el corte en grados, radios son fracciones crecientes del radio total.
# sample: progress 0.85
def planet(x=0,y=0,size=1,progress=0.85,turn=0,radii=[0.19,0.55,0.96],tone="#489cdd"):
    with move(x,y), scale(size):
        with group("surface"):
            circle(0,0,3.42,color=radial(tone,"#123862"),stroke="#6ecbe9",width=4)
            for u,v,r in [(-1.45,1.18,1.06),(-0.94,-0.53,0.74),(-0.84,-1.47,0.51),(1.31,1.02,1.15),(1.81,-1.8,0.51)]:
                polygon([(u+r*(1+0.17*sin(7*a)+0.12*cos(11*a))*cos(a),v+r*(1+0.2*sin(5*a))*sin(a)) for a in [i*pi/40 for i in range(80)]],color="#64bf98")
            for u,v,r in [(-1.6,1.82,0.82),(-0.72,1.58,0.92),(-1.72,-0.92,0.97),(0.32,-2.3,1.1),(1.6,0.85,1)]:
                ellipse(u,v,r,0.1,color="#d8f4f8",alpha=0.72)
        if progress>0:
            with rotate(turn):
                for i in [3,2,1,0]:
                    r=3.42 if i==3 else 3.42*radii[i]
                    with group(["inner","outer","mantle","crust"][i]):
                        pts=[(0,0)]
                        for j in range(81):
                            a=(j/40-1)*progress*1.94
                            pts.append((r*cos(a),r*sin(a)))
                        polygon(pts,color=["#fff1a3","#ffaf46","#d45c40","#a17963"][i])
                for s in [-1,1]:
                    line(0,0,3.42*cos(progress*1.94),s*3.42*sin(progress*1.94),color="#ffdf9c",width=3)
def draw(progress=0.85,turn=0,radii=[0.19,0.55,0.96],tone="#489cdd"):
    view(-4,4,-3.92,3.92)
    planet(0,0,1,progress,turn,radii,tone)