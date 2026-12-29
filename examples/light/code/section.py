import room
WIDTH, HEIGHT, wall, paths = room.WIDTH, room.HEIGHT, room.wall, room.paths

def draw(progress=0, direction=0, combine=0, cell=0, enter=1):
    view(-1.5, 24.5, -0.8, 15)
    a, b = int(direction), min(int(direction) + 1, 1)
    u = direction - a
    with group("room"):
        for y in range(HEIGHT):
            for x in range(WIDTH):
                if wall[y][x]:
                    rect(x, y, 1, 1, color="#6b554b", stroke="#121116", width=2, alpha=enter)
                    continue
                v = lerp(paths[a][y][x], paths[b][y][x], u) * (1 - combine)
                v += combine * min(1, sum([c[y][x] for c in paths]) / 3)
                lit = phase(progress, x, x + 1)
                rect(x + 0.03, y + 0.03, 0.94, 0.94, color=ramp(v * lit, ["#1b1a22", "#8a4a08", "orange", "#ffe9b0"]), alpha=enter)
    for i in range(5):                                   # sunlight through the window
        f = (time * 0.7 + i * 0.37) % 1
        slope = lerp(-0.5, 0.5, direction)
        arrow(-1.4 + f * 0.5, 7.5 + i - slope * 0.5, -0.5 + f * 0.5, 7.5 + i, color="#ffcb70", width=4, alpha=enter * sway(f))
    if 0 < progress < WIDTH:
        line(progress, 0, progress, HEIGHT, color="green", width=5, glow=16)
        if cell == 0:
            text(progress, 14.5, f"columna {int(progress) + 1}" if language == "es" else f"column {int(progress) + 1}", size=34, color="green")
    x, y = 4, 6                                          # where a cell gets its light
    if True:
        with group("vecinas" if language == "es" else "neighbors"), opacity(cell):
            rect(x, y, 1, 1, fill=False, stroke="ink", width=6)
            for k in (0, 1):
                rect(x - 1, y + k, 1, 1, fill=False, stroke="green", width=5)
                arrow(x - 0.5, y + k + 0.5, x + 0.3, y + 0.5, color="green", width=6)
                text(x - 0.5, y + k + 0.78, "½", size=26, color="green", font="bold")
