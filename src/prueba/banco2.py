def dibuja(t=0, brillo=16):
    vista(0,1920,0,1080)
    for i in range(200):
        x=68+94*(i%20)+4*t
        y=1025-96*int(i/20)
        if i%2==0:
            circulo(x,y,24,color="verde",brillo=brillo if i%40==0 else 0)
        else:
            rect(x-30,y-21,60,42,color="naranja",radio=7)
    for i in range(20):
        texto(68+94*i+4*t,70,"Luz "+str(i),tam=26)
