# Explainer video

Here are the two things that matter. Check what you say against the source, the code or a measurement. Make the idea happen on screen so someone watching without sound can follow it.

## Five steps

1. **Find the hard part.** What would this person predict incorrectly? Pick a concrete example that makes the surprise visible. Use their project when it helps. Verify the result and distinguish a simplified model from measured behavior. Respect the requested length. At roughly 150 words a minute, allow room to watch.
2. **Plan before writing.** For each scene jot down what runs and what the viewer discovers. Follow a few ideas far enough to explain why. Stay with the same objects when a closer view or a second run with one change can answer the next question. Choose a look that fits. Simple solid shapes on black work well. Give the active part color and let idle parts recede. Skip the caption repeating the voice.
3. **Try the hardest scene.** Work in `$HOME/Videos/<topic>/<topic>.script` with drawings in `code/` beside it, unless asked otherwise. Use the full path to `video` in the skill root (`video.exe` on Windows). Run `video topic.script -check`. Look at a few motion strips before rendering. For example, `video topic.script -check -frames scene 3 9 6 strip.png` shows six frames from seconds 3 to 9. Can you tell what moved, where it came from and what it changed? Revise and build out the rest.
4. **Render** with `video topic.script topic.mp4 -sheet sheet.png`. Check the timing again with recorded speech. Review `!` warnings and `?` pronunciations. Fix actual defects. Suggestions are optional and a clean check cannot judge the explanation.
5. **Watch the result.** Inspect `sheet.png` and any continuation sheets, then review tricky movements and listen for sync. Correct and render again as needed. Voice recordings are reused. Embed the video, link the `.mp4` and include a pasteable path on Windows. Remove temporary sheets.

## What makes a good video

A scene is a process the audience can watch as the voice explains it. For abstract ideas, let a program execute. Follow requests, values or money and show the time or cost accumulating. Slow down, stop for a prediction or run the same case again. A row of boxes advancing one click per sentence still feels like slides.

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
