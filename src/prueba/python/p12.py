def prueba():
    y,v,x,p=1.5,2.5,1024,0.43
    return f"{y:+.2f} {v:g} {x:,} {p:.0%} {{a}}"=="+1.50 2.5 1,024 43% {a}"

def dibuja(celda=0):
    if not prueba(): 1/0
    if celda>0 and celda<1:
        with grupo('celda'): rect(0,0,8,8)
