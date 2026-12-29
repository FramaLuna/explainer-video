# Room cross section, 24 by 14 cells. The y index in wall[y][x] increases upward.
WIDTH, HEIGHT = 24, 14
wall = [[x in (0, 23) or y in (0, 13) for x in range(WIDTH)] for y in range(HEIGHT)]
for y in range(7, 12):
    wall[y][0] = False                 # window
for y in range(8, 13):
    wall[y][16] = True                 # beam
for x0 in (5, 14):                      # two benches
    for x in range(x0, x0 + 5):
        wall[3][x] = True
    for y in (1, 2):
        wall[y][x0] = True
        wall[y][x0 + 4] = True

def sweep(direction, shift, vertical=False):
    """Each cell averages its two upstream neighbors."""
    n, m = (HEIGHT, WIDTH) if vertical else (WIDTH, HEIGHT)
    incoming = [[0] * WIDTH for y in range(HEIGHT)]
    outgoing = [[0] * WIDTH for y in range(HEIGHT)]
    for step in range(n):
        i = step if direction > 0 else n - 1 - step
        for j in range(m):
            total = 0
            for k in (j, j - shift):
                if step == 0:
                    total += 0.5 if (not vertical and direction > 0) else 0
                elif 0 <= k < m:
                    total += 0.5 * (outgoing[i - direction][k] if vertical else outgoing[k][i - direction])
            y, x = (i, j) if vertical else (j, i)
            incoming[y][x] = total
            outgoing[y][x] = 0 if wall[y][x] else total
    return incoming

paths = [sweep(1, -1), sweep(1, 1), sweep(-1, 1), sweep(-1, -1),
           sweep(1, 1, True), sweep(1, -1, True), sweep(-1, 1, True), sweep(-1, -1, True)]
