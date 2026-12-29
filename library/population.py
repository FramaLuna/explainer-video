# Change the fraction of a population with a trait from initial to final. Rows and columns set the population size.
# es: Población de individuos. avance interpola la proporción inicial y final de un rasgo, filas y columnas definen el censo.
# sample: progress 0.7
def population(x=0,y=0,size=1,progress=0.7,initial=0.1,final=0.8,rows=6,columns=12):
    with move(x,y), scale(size):
        n=int(rows*columns)
        p=lerp(initial,final,progress)
        step=1
        for candidate in [5,7,11,13,17,19,23]:
            if n%candidate!=0 and candidate<n/2:
                step=candidate
        for k in range(n):
            i=(k*step)%n
            a=i%columns-(columns-1)/2
            b=i//columns-(rows-1)/2
            t=phase(p*n,k,k+1)
            with move(a,b), rotate(16*sin(i*42)), scale(1-0.27*sin(t*pi)):
                color=mix("#59bfae","#ffb155",t)
                for s in [-1,1]:
                    for j in [-1,0,1]:
                        line(0,0.11*j,s*0.36,0.23*j,color="#98acbe",width=3)
                circle(0,0.21,0.156,color="#b4ccdf")
                ellipse(0,-0.05,0.27,0.33,color=color)
                line(0,0.22,0,-0.36,color="#172a38",width=3)
                for s in [-1,1]:
                    circle(0.14*s,0.02,0.055,color="#132436")
def draw(progress=0.7,initial=0.1,final=0.8,rows=6,columns=12):
    view(-columns/2,columns/2,-rows/2,rows/2)
    population(0,0,1,progress,initial,final,rows,columns)