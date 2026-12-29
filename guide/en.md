# Explainer video

Use this skill when someone would rather watch a narrated explanation than read a long answer. Start with their question. What do they already understand, and which step is hard to picture? Use their code, data or project when it helps. Make the graphics and motion show that step clearly.

Write a `.script` file describing what they hear and see. Run `video` in the skill root (`video.exe` on Windows) to draw the animation, render formulas and add narration and subtitles. Use the full path to that executable wherever the commands below say `video`. You have two ways to put things on screen.

- **`drawing`** runs a short Python-like program that draws anything in 2D or 3D. The script animates its parameters in time with the voice. Use this for anything with a shape, position or motion.
- **Built-in pieces** (text, formulas, tables, bars, code, charts, diagrams…) take one line and arrange themselves. Use them for data, calculations and labels.

Use the engine for all animation. Skip Manim and external image generators. The checker flags slideshows.

## Five steps

1. **Pin down the question.** Identify what the person wants to understand and choose an example they know. Check the facts by running the code, taking measurements or consulting the source. Say what you couldn't verify in the video. Match the length they ask for, whether that is one minute or one hour. If they don't say, take the time the explanation needs and don't cut steps to keep it short. Allow about 150 words per minute. Times are estimates until the voice is recorded and can be 10% off, so for an exact length render once and then adjust.
2. **Write the whole script** in `~/Videos/<topic>/<topic>.script` unless asked to use another folder. Put drawings and code to display in `code/` beside it. For each idea, imagine the real thing in front of you. Draw what would move. For a long video, outline the chapters first, then add and check one chapter at a time in the same script. Give each chapter its own examples and drawings. Reach the requested length with more depth, not repetition.
3. **Check it** with `video topic.script -check`. It takes a moment. Fix all errors, `!` warnings and `?` pronunciations in one pass, then check again until clean.
4. **Render** with `video topic.script topic.mp4 -sheet sheet.png`. The recorded voice shifts timings slightly. Resolve any new warnings.
5. **Inspect `sheet.png`** for the final frame of each page and paragraph and the midpoint of long animations. Longer videos continue on `sheet-2.png`. Inspect a particular motion with `video topic.script -check -frames scene 3 9 6 strip.png` (six frames from seconds 3 to 9). Look for blank screens, crowded layouts and mismatches with the narration. Fix them and repeat step 4. The engine reuses recorded speech.

Embed the video, link the `.mp4` and, on Windows, include a path the user can paste. Remove the review sheets. Rendering scene by scene or inspecting every frame slows you down. Use `-scene name` to fine-tune a single scene.

## What makes a good video

- Open with a visible result or a contradiction and return to it at the end. Let the viewer predict what happens next.
- Start with a small concrete case, then generalize. Give each idea a paragraph and change one thing at a time.
- Show each step as you say it. Add a cue every two or three seconds. Introduce an object before pointing it out.
- Show the mechanism, such as memory, intermediate steps or a moving curve. Avoid repeating the narration in text. Keep labels under eight words.
- Draw the thing itself. A port needs a crane, a ship and containers. Draw backgrounds first, then objects, then labels. Fill the frame with what matters.
- Keep one color per concept throughout. Explain where the idea breaks down.
- When comparing programs, show real code for both and use `focus` on the line under discussion.

## Writing a script

Start with the narration language and optionally a voice. Choose from `F1` through `F5` and `M1` through `M5` (default `M3`). For Portuguese, for example, set `language: pt` and write the narration and labels in Portuguese. You can mix English and Spanish engine keywords. Use `-lang en` for English messages.

Run `video -voices` to list installed voices or `video -try-voice F2 sample.wav` to hear one. For other models and languages see [Add a narration voice](voices.md).

The 31 built-in language codes are `ar bg cs da de el en es et fi fr hi hr hu id it ja ko lt lv nl pl pt ro ru sk sl sv tr uk vi`. For languages other than English and Spanish, spell out ambiguous numbers in the narration.

```text
language: en
voice: F2

# gradient | Down the mountain

The slope {up}rises to the right. If we go the {down}other way, we walk down the mountain.
    @ chart g = x -3..3 y 0..9
    @up curve f = g "x^2", point p = f 2
        tangent t = p
    @down p -> 0.5 for 2
```

Start each scene with `# name | visible title`. Write each paragraph on one line and indent its actions underneath. A bare `@` starts an action with the paragraph. `@up` fires on the word after `{up}`. Without `@`, an action waits for the previous one to finish. A comma runs actions together. Use `<x²|x squared>` for different written and spoken forms. Numbers are read aloud automatically. `//` starts a comment. Add pronunciations to `lexicon.txt` beside the script (`Kubernetes=koo ber net ees`). Common ones live in `lexicon/en.txt` in the skill root.

### Custom drawings in motion

```python
# code/room.py
width = 24
light = [[exp(-((y - 9 + x * 0.3) ** 2) / 6) for x in range(width)] for y in range(14)]   # runs once outside draw

def draw(progress=0, turn=0):            # runs each frame with parameters from the script
    view(0, 24, 0, 14)                   # custom units, y up, fit without stretching
    heatmap(0, 0, 24, 14, light, colors=["night", "orange", "#ffe9b0"], until=progress)
    with group("lamp"), move(20, 11), rotate(turn):
        circle(0, 0, 0.6, color="#ffe9b0", glow=30)
        arrow(0, 0, 0, -3, color="orange", width=6)
    text(12, 13.1, f"column {int(progress)}", size=34)
```

Save the drawing as `code/room.py` beside this second script.

```text
language: en

# light | Light in motion

Light enters {through}through the window and spreads across the room, one column at a time, until it passes under the {lamp}lamp and the lamp turns.
    @ drawing s = room progress 0
    @through s.progress -> 24 for 4 linear
    @lamp flash s.lamp, meanwhile s.turn -> 40 for 3
```

- **In the script**, `drawing s = room progress 0 name "Ana" tone green values 3 5 8 [position]` searches `code/room.py` first and then the engine library (`video -library`). Parameters can be numbers, quoted strings, colors or lists of numbers. Animate one with `s.progress -> 24 for 4 linear` or several with `s -> progress 3 turn 90`. Prefix with `meanwhile` to keep it running in the background. A drawing fills its slot. `fullscreen` covers the screen behind everything else. `flash mark zoom follow fade` accept `s.lamp`, a named `group`. `s.cell -> 1, zoom s.cell` works even if the group appears during the action. Parameters named `enter` and `exit` run from 0 to 1 on arrival and departure respectively. For continuous motion, use the built-in variable `time` directly inside `draw`. It counts seconds since the drawing appeared. Do not declare it as a parameter. A parameter with that name hides the clock.
- **Preview the drawing** with `video code/room.py -frames 0 4 6 strip.png progress 0 24 turn 0 40`. That's six frames over four seconds, with start and end values for each parameter. `video -library ship` searches by keyword and `video -library sheet.png` shows all drawings. Set the preview pose with `# sample: progress 0.7`.
- **The language** supports a subset of Python including lists, dictionaries, sets, comprehensions, common methods, f-strings, `sorted`, `key=`, `*args`, calls with `*` and `**`, nested functions, `nonlocal` and classes with `__init__` without inheritance. Comprehensions evaluate eagerly. `sin`, `sqrt`, `pi`, `radians`, `exp` and friends are built in. `rand()` and `noise(x, y, z)` are deterministic. Each frame depends only on parameters and `time`. Precompute simulations outside the function and index into a list. `import other as o`, `from other import wall` and `from other import *` search beside the drawing and then in `library/`. For example, `import ship` lets you call `ship.ship(0,0,12)`. No external packages. `read("data.csv")` and `read_json("data.json")` search the same paths. Use `coasts = read_json("coasts.json")` for the library's coastline data.
- **Shapes** include `rect(x,y,w,h)` (x,y is the bottom left corner, or the center for `text` and `formula`), `circle(x,y,r)` `ellipse(x,y,rx,ry)` `line(x0,y0,x1,y1)` `arrow(…)` `arc(x,y,r,start,end)` `sector(…)` `polygon(points)` `path(points,closed,smooth)` `svg(path,x,y,scale)` `curve(f,a,b)` `dots(points,r)` `segments(points)` `heatmap(x,y,w,h,matrix,colors,vmin,vmax,until,smooth,numbers)` `image(x,y,w,h,file)` `text(x,y,s,size,align,font)` `text_on(path,s)` `formula(x,y,"\\frac{a}{b}",size)`.
- **Style** any shape with `color`, `stroke`, `width`, `alpha`, `radius`, `dash`, `trace` (fraction drawn, 0 to 1), `glow`, `shadow`, `tip`. Positions and dimensions, including `r` and corner `radius`, use `view` units. `width`, `size`, `glow` and `shadow` use pixels at 1080p. `px(0.5)` converts half a unit to pixels. Keep text legible when shrinking a piece with `size=px(0.5,minimum=34)`. Colors accept names, `"#rrggbb"`, `mix(a,b,t)`, `ramp(t,colors)`, `hsl(h,s,l)`, `gradient(a,b,angle)` or `radial(a,b)`.
- **Use `with`** for `move(x,y)` `rotate(degrees)` `scale(k)` `clip(shape)` (for example, `with clip(0,0,10,6): heatmap(…)` limits the heatmap to that rectangle) `opacity(a)` `blur(r)` `group("name")`.
- **Animation helpers** include `phase(t,a,b)` (0 before a, 1 after b, so one parameter can sequence many changes), `smooth(t)`, `bounce(t)`, `spring(t)`, `sway(t)`, `lerp(a,b,t)`, `morph(a,b,t)`, `text_shape("O",420)`.
- **3D** starts with `camera(turn,height,distance,target,fov,background,fog)` and z points up. `turn=0` looks from −y, `turn=90` from +x. Use `fov=0` for orthographic projection, `"sky"` or `"studio"` for the background. Draw `box3(x,y,z,a,b,c)` `sphere3(x,y,z,r)` `cylinder3(x,y,z,r,h)` `cone3(…)` `torus3(x,y,z,R,r)` `tube3(points,r)` `line3` `arrow3(x0,y0,z0,x1,y1,z1)` `plane3` `cubes3([(x,y,z,color,alpha)…],side)` `mesh3(vertices,faces,colors)` `surface3(f,x0,x1,y0,y1,colors)` `model3("part.obj")` `text3(x,y,z,s)` `light3(x,y,z,color,power)`. Positions refer to centers. `floor3()` catches shadows. Use `material="metal|glass|matte|plastic|wood|water"`, `with cut3("z",value,color="orange")` for cross sections, `trace` from 0 to 1 on lines, arrows, `curve3(f,a,b)` and `vector3(x,y,z,origin=…)`, numbered `axes3(length,step)` and `grid=True` on surfaces. Also available are `wireframe=True`, `emit`, `gloss` and `with move3 rotate3(degrees,axis) scale3`. `project3(x,y,z)` returns a point in `view` units for overlaying 2D labels and arrows.

Check the library before drawing common subjects (gears, maps, cells, circuits, people, ships, waves). Use a drawing as a piece (`drawing g = globe progress 0`) or inside your own. `stroke` without `color` draws an outline. Share calculations between drawings by putting them in `code/shared.py` and using `import shared`. Animate one drawing through several states to show where each element comes from.

### Built-in pieces with `type name = data [position] [color] [size]`

- **Position** can be `top left center right bottom` (default center). Each slot holds one piece. A new piece replaces the old one. Append `below` to stack under it, as in `left below`. `clear, table t = …` starts a new page, as does each scene.
- **Colors** include `data`/`orange`, `cache`/`green`, `bad`/`pink`, `memory`/`blue`, `thread`/`violet`, `ink`, `dim`. **Sizes** are `small big huge`.

You can also specify a color as `"#rrggbb"`.

| Piece | Example |
|---|---|
| text | `text t = "The *derivative* of x²" big` (asterisks add emphasis) |
| list | `list l = "SIMD: eight at once" "Threads: four"` shows the first item. `next l` shows the next |
| formula | `formula d = "\frac{\data{x^2}}{2}"` uses LaTeX. Apply colors with `\data{} \cache{} \bad{} \memory{} \thread{} \dim{}` |
| code | `code c = file.py#part` (in `code/` between `#@ part` and `#@ end`) or `code c = "x = 1" "y = 2"` |
| table | `table t = name hp / ana 100 / bo 35`. Address parts as `t.hp`, `t.row2`, `t.2.hp` |
| bars | `bars b = "C" 12 "Python" 900 unit "ms"`. Address by name or number (`b.2`). `paint b.1 bad` colors one bar. Append `race for 6` to start all bars together and show their different finish times |
| diagram | `diagram d = a "Text" -> b "Model" -> c "Output"; a -> c` (`vertical`). Parts include `d.a`, `d.a->b` |
| network | `network r = 3 5 2`. Parts include `r.layer2`, `r.2.1` |
| strip (memory) | `strip hp = "hp" 100 35 70` or `"cells" x24`. Index from 1 with `hp.2`. `sweep hp 1..3 data for 2` moves a cursor. `sweep hp 1..32 green of 8` advances eight at a time (run several on different ranges to show threads). `hp.3 -> 7` changes a cell. `fly a.3 b.5 [color]` carries a value to another cell. `sum a.1 a.3 into b.2 7 [color]` brings several together and sets the destination to 7. `visit hp 7 2 11` jumps between cells. `sort customer amount` orders by the first strip and carries the rest along |
| chain | `chain c = 0 0 1 2 3` lists each node's parent. `jump c` moves all to their grandparents. `walk c 4 [shortening]` follows parents to the root |
| grid | `grid g = 24 8 "cells" "steps"`. Address `g.row.column`. Use `sweep g rows` or `sweep g blocks 6` (offset by one cell per row). For per-cell numbers and glow use `heatmap` in a `drawing` |
| image | `image i = photo.png` for real photos and screenshots only |
| axis | `axis life = 0..100 every 20` · `band f = life 0..95` · `range r = life 0..100 "allowed"` |
| chart | `chart g = x -3..3 y -1..9` |
| on a chart | `curve f = g "x^2" "label"` · `point p = f 1` · `points d = g 1 1.2 / 2 1.9` · `tangent t = p` · `secant s = p q` · `area a = f 0..2 [parts 8]` |
| value | `value v = "slope: " slope p decimals 2` updates automatically. Also accepts `x p`, `y p`, `area a`, `z ball`, `number 12` |
| space (3D) | `space e = x -3..3 y -3..3 z 0..6` (`no-axes`) |
| in a space | `surface s = e "x^2+y^2" [alpha 0.8]` · `curve3 h = e "cos(t)" "sin(t)" "t/4" 0..12` · `vector v = e 1 1 2 [from 0 0 0]` · `cube`, `sphere`, `torus`, `cone` followed by `c = e 0 0 1 size 1` · `ball b = e 1 2 3` or `ball b = s 2 1` on a surface · `trail c = s 2 1 steps 40 pace 0.1` traces steepest descent and carries a ball starting there along with it |

Use `one-by-one` on tables, bars or diagrams to reveal parts with `next`. Initially only the first part or table header appears. Expressions support `+ - * / ^`, `2x`, `sin cos tan exp ln log sqrt abs min max tanh sigmoid relu`, `pi`, `e`.

### Actions

`x -> something` updates a piece. Try `f -> "x^3"` (curve, surface, formula, text), `p -> 2`, `a -> 0..3`, `a -> parts 40`, `band -> 0..95`, `t.2.hp -> 7`, `b -> 1 2 3`, `v -> 12`, `c -> file.py#part` or `c -> "x = 1" "y = 2"` (code). Shared symbols move between formulas, as do shared lines between code snippets.

`flash x` (brief highlight) · `mark x [color]` (a persistent box that moves with another `mark`) · `paint x color` · `fade x` and its inverse `brighten x` · `underline "text"` · `focus c 2..3` (code lines) · `pulse r` (network) · `pulse d a b c` (diagram) · `rotate e 90` · `look e turn height [zoom]` · `zoom x` / `unzoom` · `follow x` · `clean x` (reset colors, mark and focus) · `remove x` · `clear` · `wait 1`

`flash mark paint fade brighten clean remove` accept parts, ranges and multiple targets, as in `paint n.1..7 t.2.hp bad`. Append `for 3` to specify duration. `meanwhile rotate e 180 for 10` runs in the background while other actions continue.

### Common problems

- **An action is late.** Space out cues, combine actions with commas or shorten them with `for 0.5`.
- **The screen goes blank.** Pair `clear` with its replacement (`@cue clear, text …`). Start every scene with something at `@`.
- **Content overflows or overlaps.** Use fewer pieces per page, `small` or a different slot.
- **The result feels like slides or looks sparse.** Replace successive texts or images with a `drawing` that changes.
- **A ball disappears behind a 3D surface.** Increase the height in `look e turn height` or give the surface `alpha 0.7`.
- **Nothing moves for over ten seconds.** Add a cue with `flash`, `focus` or `sweep`.

## Further reference

- Options include `-height 1080 -fps 60 -scene name -no-voice -threads 4` and `-sheets folder` (one image per scene showing the screen after each action). `-no-voice` fills missing recordings with silence and keeps cached speech. The engine writes `.srt` subtitles automatically.
- For examples, open the `.script` file in `examples/neuron/` (biology, from the whole neuron to a 3D membrane alongside a growing chart), `examples/gears/` (machines, 3D to 2D), `examples/containers/` (history, port, map and 3D container), `examples/pixels/` (triangles turning into pixels), `examples/circles/` (mathematical proof), `examples/light/` (light simulation in a room) or, mostly using built-in pieces, `examples/binary_search/` (two programs compared with code) and `examples/network/` (formulas and charts). Shared drawings are in `code/`.
- The open-source [engine](https://github.com/FramaLuna/explainer-video) is written in Flag. If a drawing needs a new feature, add it there. In the repository, `DESIGN.md` explains the design, `src/build.sh` builds, `test.sh` tests and `install.sh` updates the skill. Put reusable drawings in `library/` with an English description on line one, `# es:` on line two and `# sample:` on line three.
- Supertonic 3 downloads automatically the first time you render with a built-in voice (400 MB, `video -get-voice`) and stays in `~/.cache/supertonic3`. Formulas require LaTeX (MiKTeX, MacTeX or TeX Live). Windows records with Media Foundation and macOS 11 or newer with AVFoundation. Linux releases include a minimal FFmpeg build and its source. No separate encoder installation is required. Use `-ffmpeg` to select an installed FFmpeg. The engine explains what to install if anything is missing.
