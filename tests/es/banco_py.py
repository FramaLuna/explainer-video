def dibuja(referencia=False):
    if referencia:
        for i in range(5000):
            rect(i, i, 1, 1, color="verde")
        return
    for i in range(5000):
        x = i * 0.3 + 1
        y = (x * 2 - 1) / 3
        z = (x + y) * (y - 1) / (x + 2)
        w = (z * 0.2 + x) / 5 - y
        h = (w * w + y * y) / (z + 1)
        rect(x + h, y, w, h, color="verde")
