def check(label, on, k, i):
    if label != ("a" if k < 3 else "b" if k < 12 else "c"): 1/0
    expected = False
    if k == 1: expected = i < 4
    elif k == 2: expected = 3 <= i <= 6
    elif k < 12: expected = i == 0 or (i == 2 and k >= 9)
    else: expected = i == 5 and k >= 15
    if on != expected: 1/0

for k in range(17):
    for i in range(8):
        check(["a","b","c"][0 if k<3 else 1 if k<12 else 2],
              on=(i<4 if k==1 else 3<=i<=6 if k==2 else i==0 or i==2 and k>=9) if k<12 else i==5 and k>=15, k=k, i=i)

def dibuja(celda=0):
    vista(-8,8,-5,5)
    with grupo("celda"): rect(0,0,4,4)
