import time, random, sys
from buscar import uno_por_uno, binaria
def pasos(l,x):
    a,b,n,v=0,len(l)-1,0,[]
    while a<=b:
        m=(a+b)//2;n+=1;v.append(m)
        if l[m]==x:return n,v
        if l[m]<x:a=m+1
        else:b=m-1
    return n,v
l16=[3,7,12,18,21,26,33,38,42,47,55,61,68,74,83,90]
print("16:",[(x,pasos(l16,x)) for x in l16])
print("16 max", max(pasos(l16,x)[0] for x in l16), "ausentes max", max(pasos(l16,x)[0] for x in range(100)))
for n in (1000,10**6,2*10**6,10**9):
    r=range(n); print(n,"max pasos", max(pasos(r,x)[0] for x in (0,n-1,-1,n)), n.bit_length())
L=list(range(10**6)); r=random.Random(1)
q=[r.randrange(10**6) for _ in range(200)]
def med(f,q):
    t=time.perf_counter()
    for x in q:f(L,x)
    return (time.perf_counter()-t)/len(q)
for _ in range(3): print("lineal ms",med(uno_por_uno,q)*1e3,"binaria us",med(binaria,q*50)*1e6, "peor lineal ms", med(uno_por_uno,[10**6-1]*20)*1e3)
S=L[:]; r.shuffle(S)
t=time.perf_counter(); sorted(S); print("ordenar ms",(time.perf_counter()-t)*1e3)
print(sys.version)
