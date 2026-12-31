[Español](README.es.md)

# Explainer Video

A skill for AI agents (Claude Code, Codex and others that support skills). Ask a question and your AI quickly makes a narrated video to explain it, with graphics and animations made for your question, so you don't have to read a text answer. Videos can be any length, from one minute to an hour. You get an MP4 with 2D and 3D animation and a subtitle file.

- "Explain with a video why there are two high tides a day."
- "Show me in a video why this code is slow."
- "Show me how this part of my project works."
- "Make a one-hour video that teaches me how neural networks work, step by step."

![Animated scenes of container shipping, a neuron, light and gears](docs/demo.webp)

## Install

Paste this prompt into your AI agent (see [INSTALL.md](INSTALL.md)):

```text
Install the explainer-video skill from https://github.com/FramaLuna/explainer-video by following its INSTALL.md.
```

Then ask your AI a question, such as *"Show me in a video where my program spends its time."*

Or install it by hand: download the package for your operating system and CPU from [Releases](https://github.com/FramaLuna/explainer-video/releases/latest), extract it, and put the `explainer-video` folder in `~/.claude/skills/` (Claude Code) or `~/.codex/skills/` (Codex). The macOS executable is unsigned; if macOS blocks it, verify the archive against the release's `SHA256SUMS` and choose **Open Anyway** in Privacy & Security for the executable you trust.

### Voice and platforms

The built-in voice (Supertonic 3) is the default and needs no setup. On first use it downloads about 400 MB and supports 31 languages and ten voices. It uses your GPU when it can and the CPU otherwise. Release packages include everything needed to record MP4 files.

You can also use any other text-to-speech program or service, including for languages the built-in voice lacks. A small text file tells the engine which program to run without recompiling, and using only custom voices skips the 400 MB download. Ask your agent to set one up (for example, *"Use Piper for the narration"*) or follow [guide/voices.md](guide/voices.md); [voices/](voices/) has examples for Piper (free, runs on your computer), servers compatible with the OpenAI speech API and ElevenLabs.

| Feature | Windows | macOS | Linux |
|---|---|---|---|
| Recording | Media Foundation | AVFoundation (macOS 11+) | Bundled minimal FFmpeg |
| Formulas (optional) | [MiKTeX](https://miktex.org/download) | `brew install --cask mactex-no-gui` | `sudo apt install texlive-latex-extra dvisvgm` |
| 3D drawings | GPU | GPU | GPU with a Vulkan driver, or `sudo apt install mesa-vulkan-drivers` to use the CPU |
| Built-in voice | GPU, or CPU | GPU on Apple silicon with macOS 14+, or CPU with macOS 13.4+ | GPU with a Vulkan driver, or CPU |

## How it works

The agent writes a plain-text script and drawing programs in a subset of Python. An engine written in [Flag](https://github.com/FramaLuna/flag-lang) renders the drawings in sync with the narration. On a Windows PC with a GTX 1070, rendering two to three minutes of 1080p video at 60 fps takes under a minute.

![Frames from five videos: gears, a neuron, container shipping, pixels and circles](docs/frames.jpg)

A script ties visual actions to spoken words (`light.script`):

```text
language: en

# light | Light in motion

Light enters {through}through the window and spreads across the room, one column at a time, until it passes under the {lamp}lamp and the lamp turns.
    @ drawing s = room progress 0
    @through s.progress -> 24 for 4 linear
    @lamp flash s.lamp, meanwhile s.turn -> 40 for 3
```

The drawing lives beside the script in `code/room.py` and runs directly in the engine:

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

To try an example yourself, run the executable from the skill folder with the path to your script:

```sh
./video light.script -check
./video light.script light.mp4 -sheet sheet.png
./video -library
```

Set `language: en` for English or another supported code such as `pt` for Portuguese. If you omit the voice, the engine uses your configured voice or defaults to M3 at 0.9×. You can choose another built-in voice (`F1`–`F5` and `M1`–`M5`) or a custom voice such as `voice: piper`. Pass `-ffmpeg` to prefer an installed FFmpeg. See the [technical reference](guide/reference-en.md) for the full language, and [examples](examples/) for English `.script` and Spanish `.guion` files.

## Drawing library

Scripts can use any of the 53 built-in animated drawings directly or import them into custom drawings.

![The library drawings with their names](docs/library.jpg)

## Build from source

You need `flagc` 0.9.0 from [Flag](https://github.com/FramaLuna/flag-lang/releases) and a C compiler. Tests use Python 3.10 or later, and the full suite uses FFmpeg and ffprobe to check its output. On Linux, local builds use the system FFmpeg by default; to build the release encoder too, install make, pkg-config and NASM and run `BUILD_RECORDER=1 ./libraries.sh`.

```sh
./libraries.sh
export FLAGC=/path/to/flagc
src/build.sh
./test.sh
python3 guide/check.py ./video
./install.sh                     # or ./install.sh ~/.codex/skills
```

`./install.sh` defaults to Claude Code and backs up an existing installation under `build/`. See [DESIGN.md](DESIGN.md) for the engine architecture and [CHANGELOG.md](CHANGELOG.md) for release notes.

## Licenses

The engine is [MIT](LICENSE). [Supertonic 3](https://huggingface.co/Supertone/supertonic-3) by Supertone downloads separately under OpenRAIL-M, which imposes usage conditions. Source Sans Pro (Adobe) and Cascadia Mono (Microsoft) use the OFL. Coastlines come from [Natural Earth](https://www.naturalearthdata.com) and are in the public domain.

Release packages include [ONNX Runtime](https://github.com/microsoft/onnxruntime), DirectML on Windows and [wgpu-native](https://github.com/gfx-rs/wgpu-native) on Linux and macOS. Linux packages also include a standalone GPL FFmpeg executable with x264, plus sources and build instructions in `lib/ffmpeg-source.tar`. Third-party licenses are in `licenses/`.
