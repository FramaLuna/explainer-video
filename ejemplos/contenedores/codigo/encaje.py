def dibuja(giro=0,alto=1.6,desfase=0):
    camara(giro,21,12,[0,0,0.25],36)
    caja3(0,0,-0.7,6,2.4,2.4,color="#e58b36")
    for lado in [-1,1]:
        for i in range(18):
            caja3(-2.78+i*0.327,1.21*lado,-0.7,0.11,0.08,2.18,color="#ffb052")
        for i in [-1,1]:
            x=lado*2.91
            y=i*1.11
            caja3(x,y,0.5,0.22,0.22,0.18,color="#eff3e4")
            caja3(x+desfase,y,0.65+alto,0.2,0.2,0.22,color="#6beac2")
        caja3(desfase,1.11*lado,alto+0.88,6,0.18,0.28,color="#57c7aa")
        caja3(2.91*lado+desfase,0,alto+0.88,0.18,2.23,0.28,color="#57c7aa")
        for k in [-1,1]:
            caja3(lado*3.02,k*0.54,-0.7,0.08,1.04,2.15,color="#be682f")
            caja3(lado*3.08,k*0.32,-0.7,0.05,0.055,2.05,color="#fece81")
