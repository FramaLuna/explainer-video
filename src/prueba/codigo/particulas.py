import random
random.seed(12)
particulas = [(random.uniform(0, 16), random.uniform(0, 9), random.uniform(0.2, 1.2)) for _ in range(48)]

def dibuja(tono="azul", entra=0, sale=0):
    vista(0, 16, 0, 9)
    for i, (x, y, v) in enumerate(particulas):
        u = (x + tiempo * v) % 16
        with grupo(f"p{i}"):
            circulo(u, y, (0.06 + v*0.12)*entra*(1-sale), color=tono, alfa=0.08+v/6)
