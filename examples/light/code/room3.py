import room
WIDTH, HEIGHT, wall, paths = room.WIDTH, room.HEIGHT, room.wall, room.paths

def draw(progress=0, turn=0, cut=0):
    camera(28 + turn, 22, 40, target=(12, 6, 6), fov=36)
    box3(12, 6, -0.25, 24, 12, 0.5, color="#4b5670")
    box3(12, 12.2, 7, 24, 0.4, 14, color="#59657f")
    with group("window"):
        for y, l in [(1.5, 3), (10.5, 3)]:
            box3(0, y, 7, 0.4, l, 14, color="#66718c")
        box3(0, 6, 3.5, 0.4, 6, 7, color="#66718c")
        box3(0, 6, 13, 0.4, 6, 2, color="#66718c")
        box3(-0.12, 6, 9.5, 0.14, 6, 5, color="#ffca75", emit=0.48)
        for y in (3, 6, 9):
            box3(0.21, y, 9.5, 0.22, 0.18, 5.1, color="#32445e")
    for x in (7.5, 16.5):
        box3(x, 6, 3.5, 5, 8, 0.5, color="#a5683a")
        for dx in (-2.2, 2.2):
            box3(x + dx, 6, 1.6, 0.5, 7, 3.2, color="#74482a")
    cells = []
    for x in range(1, 23):
        lit = phase(progress, x, x + 1)
        if lit <= 0:
            continue
        for y in range(3, 9):
            single = 1 if y == 5 else 1 - cut
            for z in range(1, 13):
                v = paths[0][z][x] * lit * single
                if v > 0.04 and not wall[z][x]:
                    cells.append((x + 0.5, y + 0.5, z + 0.5, ramp(v, ["#ec6910", "#ffb32f", "#ffec99"]), 0.115 * v + cut * 0.6 * v))
    cubes3(cells, side=0.74, emit=0.7)
