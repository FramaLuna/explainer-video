# Perfil urbano. Cantidad de edificios, avance de construcción y tono de fachadas.
# muestra: avance 0.7
def ciudad(x,y,ancho,cantidad=16,avance=1,tono="#466682"):
    w=ancho/int(cantidad)
    for i in range(int(cantidad)):
        u=x+i*w
        h=(0.12+0.15*(sin(i*7.7)+1)/2+0.08*cos(i*3))*ancho*tramo(avance,0.28*(i%5)/5,0.7+0.3*(i%3)/2)
        rect(u,y,w*0.94,h,color=mezcla(tono,"#172838",0.45*(i%3)))
        if i%4==1:
            linea(u+w/2,y+h,u+w/2,y+h*1.22,color=tono,ancho=3)
        for j in range(int(h/w*3)):
            for k in range(3):
                if (i+5*j+k)%4:
                    rect(u+w*(0.12+k*0.27),y+(j*0.33+0.1)*w,w*0.13,w*0.14,color="#ffe8a3" if (i+j+k)%5==0 else "#87afc7")
def dibuja(avance=1,cantidad=16,tono="#466682"):
    vista(0,16,0,8)
    ciudad(1,1,14,cantidad,avance,tono)
