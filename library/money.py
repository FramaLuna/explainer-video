# Reveal a stack of coins next to a banknote with a custom face value.
# es: Billete con denominación y pila de monedas. Avance determina cuántas aparecen.
# sample: progress 0.7
def money(x,y,width,value=100,coins=8,progress=1):
    with move(x,y), scale(width/10):
        rect(0,0,9,4,color="#65c9a6")
        rect(0.2,0.2,8.6,3.6,color="#285e58")
        rect(0.26,0.26,8.48,3.48,color="#65c9a6")
        for i in range(16):
            ellipse(4,2,1.8-i*0.055,1.6-i*0.05,color="#337466" if i%2==0 else "#65c9a6")
        ellipse(4,2,1.35,1.17,color="#275952")
        text(4,2,str(int(value)),size=px(1),color="#eaffd9")
        for i in [1,8]:
            text(i,2,"$",size=px(1.1),color="#275952")
        for j in range(int(coins*progress)):
            h=0.28*j
            ellipse(8,h,2,0.57,color="#b77435")
            ellipse(8,h+0.15,2,0.57,color="#ffd070")
            ellipse(8,h+0.15,1.56,0.39,color="#edaa4d")
def draw(progress=1,value=100,coins=8):
    view(-2,12,-1.5,5.5)
    money(0,0,10,value,coins,progress)
