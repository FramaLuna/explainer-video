[Español](README.es.md)

# Explainer Video

This skill lets your AI explain things in a narrated video instead of giving you a long answer to read. It creates graphics and animations for your question. Ask for any length, from a one-minute summary to an hour-long lesson.

- “Explain with a video why there are two high tides a day.”
- “Show me in a video why this code is slow.”
- “Show me how this part of my project works.”
- “Make a one-hour video that teaches me how neural networks work, step by step.”

![Animated scenes of container shipping, a neuron, light and gears](docs/demo.webp)

It works with Claude Code, Codex and other agents that support skills. You get an MP4 with 2D and 3D animation and a subtitle file.

The agent writes a script and short drawing programs. An engine written in [Flag](https://github.com/FramaLuna/flag-lang) animates the drawings in sync with the narration. On a Windows PC with a GTX 1070 it can render two to three minutes of video at 1080p and 60 fps in under a minute.

## Install

1. Download the archive for your operating system and CPU from [Releases](https://github.com/FramaLuna/explainer-video/releases/latest) and extract it. Choose the platform package, which includes the executable.
2. Move any previous `video-explicativo` or `explainer-video` folder outside the agent's skills directory. Put the new `explainer-video` folder there, keeping just one copy per agent.
   - Claude Code uses `~/.claude/skills/`.
   - Codex uses `~/.codex/skills/`.
3. Ask your AI a question, such as *“Can you show me in a video where my program spends its time?”*

The voice model supports 31 languages and ten voice profiles. It downloads on first use (about 400 MB). The release packages include everything needed to record MP4 files.

| Feature | Windows | macOS | Linux |
|---|---|---|---|
| Recording | Media Foundation | AVFoundation (macOS 11+) | Bundled minimal FFmpeg |
| Formulas (optional) | [MiKTeX](https://miktex.org/download) | `brew install --cask mactex-no-gui` | `sudo apt install texlive-latex-extra dvisvgm` |
| 3D drawings | Built in | Built in | Vulkan driver, or `sudo apt install mesa-vulkan-drivers` for software rendering |

Speech synthesis uses a DirectX 12 GPU on compatible Windows systems and the CPU elsewhere. The macOS executable is unsigned. If macOS blocks it, verify the archive against the release's `SHA256SUMS` and use **Open Anyway** in Privacy & Security for the executable you trust.

## Inside a video

The script ties actions to spoken words. Save this as `light.script`.

```text
language: en

# light | Light in motion

Light enters {through}through the window and spreads across the room, one column at a time, until it passes under the {lamp}lamp and the lamp turns.
    @ drawing s = room progress 0
    @through s.progress -> 24 for 4 linear
    @lamp flash s.lamp, meanwhile s.turn -> 40 for 3
```

Save the drawing beside the script in `code/room.py`. The engine runs a subset of Python directly.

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

Read the [English guide](guide/en.md) for the full language and workflow. To try the example yourself, run the executable from the skill folder with the paths to your files.

```sh
./video light.script -check
./video light.script light.mp4 -sheet sheet.png
./video -library
```

Set `language: en` for English narration or use another supported language code such as `pt`. Choose `voice: F2` or any voice from F1–F5 and M1–M5. M3 is the default. Use `-ffmpeg` to prefer an installed copy of FFmpeg. The [examples](examples/) include English `.script` and Spanish `.guion` files.

![Frames from five videos about gears, neurons, shipping, pixels and circles](docs/frames.jpg)

## Drawing library

Use any of the 51 animated drawings directly or import it into your own drawing.

![Library drawings with their names](docs/library.jpg)

## Build from source

Get `flagc` 0.9.0 from [Flag](https://github.com/FramaLuna/flag-lang/releases) and a C compiler. The tests use Python 3.10 or later. The full suite uses FFmpeg and ffprobe to inspect its output. On Linux, local builds use the system FFmpeg by default. To build the release encoder too, set `BUILD_RECORDER=1` when running `./libraries.sh` with make, pkg-config and NASM installed.

```sh
./libraries.sh
export FLAGC=/path/to/flagc
src/build.sh
./test.sh
python3 guide/check.py ./video
./install.sh                     # or ./install.sh ~/.codex/skills
```

The installer defaults to Claude Code and backs up both skill names under `salida/`. See [DESIGN.md](DESIGN.md) for the engine architecture and [CHANGELOG.md](CHANGELOG.md) for release notes.

## Licenses

The engine is [MIT](LICENSE). [Supertonic 3](https://huggingface.co/Supertone/supertonic-3) by Supertone downloads separately under OpenRAIL-M, which imposes usage conditions. Source Sans Pro (Adobe) and Cascadia Mono (Microsoft) use the OFL. Coastlines come from [Natural Earth](https://www.naturalearthdata.com) and are in the public domain.

Packages include [ONNX Runtime](https://github.com/microsoft/onnxruntime), DirectML on Windows and [wgpu-native](https://github.com/gfx-rs/wgpu-native) on Linux and macOS. Linux packages also include a standalone GPL FFmpeg executable with x264, plus sources and build instructions in `lib/ffmpeg-source.tar`. See `licencias/` for third-party licenses.
