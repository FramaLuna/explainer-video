# Explainer video

## Build the world before the voice

Build one experiment worth watching before writing narration. Predict a mistake the viewer might make. Verify the answer with code, measurements or a source. Illustrating paragraphs makes slides.

1. **Simulate** the program or process. Follow requests, values and costs. Keep the black background unless asked otherwise. Skip recurring title bars. Work in `$HOME/Videos/<topic>/code/` unless directed elsewhere. Use the skill's full path to `video` (`video.exe` on Windows).
2. **Watch silently** with `video code/flow.py -frames 0 6 12 strip.png t 0 6`. Improve it until the cause and effect are clear. Make this the standard for every experiment.
3. **Change one thing and replay.** Longer videos deserve proportionally more work. Cut a topic before adding a card. Now write `topic.script` about what just happened and where to look next.
4. **Inspect** every row of `video topic.script -check -sheet sheet.png`. Red means still. Recording requires 45% motion from the objects themselves in scenes of eight seconds or longer, without long freezes or repeated bursts. Camera moves and indicators alone won't do. Fix every block. Suggestions are optional.
5. **Render** with `video topic.script topic.mp4 -sheet sheet.png`. Watch all sheets silently. Write what a viewer learns from each scene. Name the weakest, rebuild it and render again. Look again and check sync, pronunciation and legibility before delivering. Embed and link the MP4, include a pasteable Windows path and remove temporary sheets.

Here a slow first delivery holds up the others. Simulate once in `code/flow.py`. The clock plays the events back.

```python
events = []
clock = 0
for value, cost in [(8, 4), (5, 1), (3, 1)]:
    events.append((clock, clock + cost, value))
    clock += cost

def draw(t=0):
    view(0, 16, 0, 9)
    for a, b, value in events:
        u = phase(t, a, b)
        color = "accent" if a == 0 else "secondary"
        x = lerp(2, 14, u)
        y = 7 - (8 - value) * 0.8
        rect(x-0.7, y-0.7, 1.4, 1.4, color=color, radius=0.2)
        text(x, y, str(value), color="black", size=58)
        rect(2+2*a, 1, 2*(b-a)*u, 0.6, color=color)
```

```text
language: en
# delivery
The first value takes four ticks to arrive. {fast}The next two need just one tick each.
    @ drawing g = flow, g.t -> 4
    @fast g.t -> 6
```

A drawing parameter runs until its next change, even across paragraphs and pauses. Speed changes blend smoothly. The last stretch ends with the scene’s narration. To stop earlier use `until fast`, `until next` (the next spoken marker in this paragraph), `until end` (paragraph end) or `for 2` (seconds). Add `linear` for constant speed.

Open the [reference](reference-en.md) as needed for syntax, styles, library drawings, 3D, voices and troubleshooting. See [cache](../examples/cache/) for a longer simulation.
