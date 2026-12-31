# Designing an engine for visual explanations

A script describes what the audience hears and what moves on each word. The engine handles speech, timing, layout, rendering and subtitles. [The skill](SKILL.md) directs an agent to a single [English](guide/en.md) or [Spanish](guide/es.md) guide.

Tables, charts and diagrams cover familiar subjects. To explain how light enters a room or why a gear turns, an author needs to draw the mechanism. The `drawing` piece runs a small program in a familiar subset of Python. The engine implements that language in [Flag](https://github.com/FramaLuna/flag-lang). Rendering requires no Python runtime.

## From a script to a frame

The `drawing s = room progress 0` action looks for `code/room.py` beside the script, then `library/room.py` beside the executable. Arguments bind to parameters of `draw`, leaving omitted parameters at their defaults. A drawing fills the available space in its slot. `fullscreen` places it behind all other pieces.

`s.progress -> 24 for 4 linear` animates one parameter at constant speed. `s -> progress 3 turn 90 for 2` changes several together. Interpolate numbers and lists, blend colors and switch strings. A `meanwhile` action leaves the timeline free for other changes. Parameters called `enter` and `exit` let the author control the drawing's appearance and disappearance.

On an update, `until arrival linear` ends at the same recorded word time as `@arrival`. The next spoken marker after the action starts defines `until next`, falling back to the paragraph end. Use `until end` to reach the end directly. An untimed drawing update runs in the background until that parameter changes again or the scene narration ends. Resolve these tracks after placing the paragraphs. Numeric tracks use monotone cubic interpolation with a common velocity at each join. Explicit durations retain their previous behavior.

The example in [the reference](guide/reference-en.md#custom-drawings-in-motion) calculates a light field once, then draws successive columns and rotates an arrow. Named groups expose parts of a drawing to the script. For instance, `flash s.lamp` highlights just the lamp. The [light example](examples/light/) builds on the same idea with a 3D room and a cross section.

## Deterministic drawing programs

Run module-level code once and freeze its state. Each frame depends on the drawing parameters, the language and `time` in seconds since the drawing appeared. That lets multiple workers render independent frames. A simulation that depends on its previous state must compute the sequence during setup. The frame function then looks up the appropriate state.

- The interpreter supports functions with defaults and keyword arguments, closures, comprehensions, collections, f-strings, context managers, classes without inheritance and imports of drawing modules. The guide lists the supported operations. There is no dependency on Python packages.
- Expose common math functions directly. Seed `rand()` consistently across frames and runs. Use `noise(x,y,z)` for smoothly varying noise.
- Bound execution and report a runaway program at the offending line. Diagnostics should give the file, line, expected form and a repair an author can apply without reading engine code.

## Geometry and appearance

A `view` maps the author's coordinates to the available rectangle, preserving proportions with y pointing up. Geometry, including corner radii, uses those coordinates. Stroke widths, font sizes, glows and shadows use pixels at 1080p. `px(0.5, minimum=34)` converts half a world unit into pixels with a lower bound for legibility.

Compose shapes, paths, text, formulas, images and heatmaps with transforms and clipping. Scope changes with `with` so a transformation affects only its children. Use `phase` to follow an event in a precomputed simulation, `lerp` for interpolation and `morph` to transition between shapes.

In 3D, z points up. `camera` sets the viewpoint and projection. Primitives, meshes, sampled surfaces, OBJ models and batches of cubes share materials and lighting. `cut3` reveals an interior and `floor3` receives shadows. Use `project3` to project points back into `view` coordinates for 2D overlays. Keep labels readable as the camera moves.

## Checking motion

At four samples per second, reuse validation geometry. Compare projected 3D bounds, 2D bounds and path landmarks before script camera transforms. Ignore text, tint, fades, centered pulses and isolated dots. If a majority of shapes share a changing brush transform, project their previous landmarks into the new view and measure only the residual motion. Cap the contribution of thin lines, bars and moving labels among repeated cells. These heuristics can miss hand-coded camera moves or nested transforms. A displacement of five pixels and roughly 1,100 square pixels swept at 1080p exclude small drift while counting moving values. The estimate misses some motion inside fixed bounds and can mispair shapes when a loop changes length. Review strips for the meaning of the movement.

Stop MP4 creation below 45% moving samples in scenes of at least eight seconds, after ten seconds still, or for four equal short steps separated by pauses. Also stop after three consecutive paragraphs with movement in the first half and a still tail lasting at least a third of the paragraph and over two seconds. A local `hold 2` ends running automatic tracks and reserves up to four seconds for reading. Count those samples separately. A check can always generate a sheet. Each row has six equally spaced frames and a timeline of all samples, green for motion, red for stillness and gray for declared pauses. Scale and coverage suggestions stay separate. Track overlapping labels over consecutive samples so crossing paths remain usable.

## Languages

English is the engine vocabulary. [lang/es.txt](lang/es.txt) maps it to Spanish by context. The same word can refer to a drawing function, a script verb or a parameter. Resolve identifiers in context and respect user-defined names. Normalize keywords before execution, leaving quoted labels and user data intact. A script may mix languages. The narration language controls speech, number formatting and translated labels. `-lang` overrides the language of diagnostics.

The Spanish dictionary ships embedded. Additional dictionaries live beside it as `lang/<code>.txt`. Drawing entries pair parameters by position. Library entries map modules, imported functions and groups. Pronunciation overrides live in `lexicon/<code>.txt`. A vocabulary file alone cannot teach the speech model a new language.

Check vocabulary against both guides with `python3 guide/check.py ./video`. Test examples and fixtures in both languages. Compare rendered output as well as successful parsing.

## Narration providers

A script selects an installed voice by name. Keep executable commands in trusted user or installation folders. Never discover commands beside a script. Selection validates the language before loading its pronunciation dictionary. Listing and checking need neither the program nor the model. See [Add a narration voice](guide/voices.md) for the command protocol.

Split paragraphs into sentences with separate written and spoken forms. Deduplicate missing recordings by provider, definition, voice, settings, language and spoken text. A provider receives those sentences and returns audio through the shared trimmer and normalizer. Supertonic batches by length and seeds synthesis independently of cache storage. A command can process one sentence or an entire JSON Lines file. Import its WAVs through a band-limited resampler.

Use the CPU for one or two missing sentences to avoid GPU startup costs. Otherwise run the four Supertonic models in an isolated worker. Windows uses DirectML on a hardware adapter, preferring dedicated video memory. Linux and Apple silicon use the ONNX Runtime WebGPU plugin with a high-performance preference. On Linux, verify that Vulkan sees a hardware adapter because the runtime can enumerate PCI hardware even when only a software driver is usable. Intel Macs use the CPU.

The plugin and its runtime require glibc 2.28 on Linux and macOS 14 on Apple silicon. Keep the macOS 13.4 CPU runtime separate. If the accelerator fails, produces invalid audio or goes two minutes without progress, the parent synthesizes the missing clips on the CPU. Keep the same eight-sentence batches across devices. Changing padding can affect predicted durations.

Publish completed mono 44.1 kHz signed 16-bit recordings atomically in `cache/voice/`. Recover word timings from the recorded length and pauses. Use the same timings for animation cues and subtitles. A check without a cached recording estimates its duration from the text.

## Engineering priorities

- Prefer a small general operation when it can express many subjects. A reusable drawing belongs in the library.
- Choose defaults that already look good against the dark background with the built-in palette and fonts.
- Make `-check` fast and actionable. Catch bad timing, overlapping labels, empty pages and long stretches without movement before rendering.
- Cache recorded speech and compiled formulas. Reuse still frames. Aim to render ten minutes of animation in one or two minutes on a suitable machine.

## Source map

Build with Flag 0.9.0 and a C compiler. `./libraries.sh` prepares the runtime libraries, `src/build.sh` builds the executable and `./test.sh` runs the tests. See the [build instructions](README.md#build-from-source).

| File under `src/` | Responsibility |
|---|---|
| `main.flg` | Command line, orchestration, preview sheets and parallel rendering |
| `lang.flg` | Dictionaries, language detection and translations |
| `theme.flg` | Per-scene palette, headings and font selection |
| `script.flg` | Script parsing, page layout, scene construction and checks |
| `pieces.flg` | Piece measurement, creation and actions |
| `scene.flg` | Shapes, animation and one painter per worker |
| `canvas.flg` | Exact coverage for 2D fills and conversion to NV12 |
| `space.flg` | CPU renderer for built-in 3D chart pieces |
| `typeface.flg`, `tex.flg`, `expressions.flg` | Text, formulas and expressions |
| `voice.flg` | Pronunciation, sentences, audio cache, timings and subtitles |
| `voice_provider.flg` | Voice discovery, selection and dispatch |
| `voice_supertonic.flg`, `ort.flg` | Supertonic 3 download and synthesis with ONNX Runtime |
| `voice_command.flg`, `voice_wav.flg` | External speech commands, WAV decoding, resampling and samples |
| `mp4.flg`, `mp4_windows.flg`, `mp4_macos.flg` | Recording with Media Foundation on Windows, AVFoundation on macOS or a separate FFmpeg process |
| `recorder-linux.sh` | Build the standalone Linux encoder from the distributed sources |
| `vm.flg` | Drawing language parser, compiler and virtual machine |
| `drawing.flg`, `drawing2.flg`, `drawing3.flg` | Drawing piece and callable functions |
| `painter.flg` | 2D drawing renderer |
| `world3.flg`, `wgpu.flg` | Direct3D 11 on Windows and wgpu with Vulkan or Metal on Linux and macOS |
