def draw(turn=0,height=1.6,offset=0):
    camera(turn,21,12,[0,0,0.25],36)
    box3(0,0,-0.7,6,2.4,2.4,color="#e58b36")
    for side in [-1,1]:
        for i in range(18):
            box3(-2.78+i*0.327,1.21*side,-0.7,0.11,0.08,2.18,color="#ffb052")
        for i in [-1,1]:
            x=side*2.91
            y=i*1.11
            box3(x,y,0.5,0.22,0.22,0.18,color="#eff3e4")
            box3(x+offset,y,0.65+height,0.2,0.2,0.22,color="#6beac2")
        box3(offset,1.11*side,height+0.88,6,0.18,0.28,color="#57c7aa")
        box3(2.91*side+offset,0,height+0.88,0.18,2.23,0.28,color="#57c7aa")
        for k in [-1,1]:
            box3(side*3.02,k*0.54,-0.7,0.08,1.04,2.15,color="#be682f")
            box3(side*3.08,k*0.32,-0.7,0.05,0.055,2.05,color="#fece81")
