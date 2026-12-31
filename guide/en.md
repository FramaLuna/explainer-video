# Explainer video

## Build the world before the voice

Writing paragraphs first and illustrating each one is how slide decks get made. Start with a question the viewer might get wrong. Verify the answer against a source, code or a measurement.

1. **Build one working model before writing narration.** Use the person's data or program when possible. Simulate it. Let requests travel, values change hands and costs add up. Pick a look that makes the active part easy to follow. Work in `$HOME/Videos/<topic>/code/` unless asked otherwise. Use the full path to `video` in the skill root (`video.exe` on Windows).
2. **Watch it silent.** Try `video code/flow.py -frames 0 6 12 strip.png t 0 6`. Can you see what happened and why? Improve the model until you can. A clock that advances one step per paragraph and waits after every gesture is still a slide show.
3. **Run experiments on that same model.** Predict the outcome, change one thing, zoom in and replay. A longer video means more experiments. Only now write `topic.script`. Comment on what just happened and what to watch next. Skip numbered cards and captions that repeat the voice.
4. **Check time** with `video topic.script -check -sheet sheet.png`. Each row samples one scene. Red means still, green means moving. Look at every page. Where red dominates, show the missing work. Fix frozen scenes before rendering. Suggestions are optional.
5. **Render** with `video topic.script topic.mp4 -sheet sheet.png`. Review again with the recorded voice. Check sync, pronunciation and legibility. Correct and render again. Embed the result, link the MP4 and include a pasteable path on Windows. Remove temporary sheets.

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
