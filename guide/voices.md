# Add a narration voice

Ask the person before sending narration to an online service or spending money, even for a sample. A voice definition authorizes a program to run with your account's permissions. Review the program and its arguments before installing it. A received script can select any installed voice. Use `-check` to inspect it or force a local voice with `-voice M3` before rendering.

## Try Piper locally

1. Install Piper in an environment of your choice. Get the Lessac model and its matching configuration from [Piper voices](https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/lessac/medium). Check the model license.
2. Create `~/.config/explainer-video/voices/` (on Windows, under the user profile). Put `en_US-lessac-medium.onnx` and `en_US-lessac-medium.onnx.json` there. Copy [the Piper example](../voices/piper.txt.example) there as `piper.txt` or write this UTF-8 file.

```text
about: Piper, Lessac (US English)
languages: en
command: piper --model en_US-lessac-medium.onnx --input-file {text_file} --output-file {output}
```

3. Run `video -voices`. Check that the path and languages match. Run `video -try-voice piper sample.wav "A quick sound check."` and listen. The sample uses the supplied text literally, in the message language if supported or the first listed language otherwise. Put `-lang en` or `-lang es` before the sample command to choose between those two.
4. Set `language: en` and `voice: piper` on separate lines above the first scene. Run `video topic.script -check`, then `video topic.script topic.mp4`. To override a script, use `video topic.script topic.mp4 -voice piper`.

That command loads the model again for every sentence. For anything longer than a test, load it once. Copy [piper_batch.py](../voices/piper_batch.py) beside the definition and change its command. Use the Python where you installed `piper-tts` (on Windows `python` or its full path). In our test, 42 sentences took 12 seconds instead of 74.

```text
command: python3 piper_batch.py en_US-lessac-medium.onnx {jobs}
```

The command line wins over the script, then the default in `VIDEO_VOICE`, then `M3`. Names may contain ASCII letters, digits, underscores and hyphens and cannot begin with a hyphen. F1–F5 and M1–M5 always select Supertonic 3. Only Supertonic needs its download (`video -get-voice`). Set `VIDEO_VOICE_DIR` to change the model folder and `VIDEO_VOICE_CPU=1` to force CPU speech. For three or more missing sentences the engine tries DirectML on Windows, Metal on Apple silicon (macOS 14+) or Vulkan on Linux and reports the device. It falls back to the CPU automatically. The built-in voice requires macOS 13.4 or later on Macs.

Set `VIDEO_VOICES_DIR` to an absolute path to replace the user definitions folder. The engine searches that folder first, then `voices/` beside the executable. It never searches beside the script. Listing and checking read definitions without launching commands.

## Command format

Write one `key: value` per line. Blank lines and lines beginning with `#` or `//` are ignored. Required fields are `languages` (space-separated codes such as `en es cy pt-BR`) and `command`. Match the script code exactly. Codes follow the same naming rules as voices. Optional fields are `about` (description), `parallel` (1–32 processes, default 1) and `secrets` (space-separated environment variable **names** to redact in diagnostics).

The program runs directly in the definition folder. Use a full path, a relative path starting with `./`, or a name on PATH. Single or double quotes group arguments. Backslashes are literal. There is no shell, variable expansion, piping or redirection. The program name must be fixed. The engine replaces placeholders inside each argument after splitting.

| Placeholder | Value |
|---|---|
| `{output}` | Absolute path where the program must write one WAV |
| `{language}` | Selected speech code |
| `{text_file}` | Path to the UTF-8 sentence |
| `{text}` | Sentence in an argument, subject to OS length limits and visible to process viewers |
| `{jobs}` | Path to a UTF-8 JSON Lines file with all missing sentences |

For a single sentence use `{output}`. With neither text placeholder the program receives UTF-8 on stdin until EOF. Prefer stdin or a file for long or private text. Scripts apply pronunciation overrides and read numbers in English and Spanish before synthesis.

For a heavy model use `command: python3 batch.py {jobs}`. One call replaces all per-sentence processes. Omit `{output}`, `{text}` and `{text_file}`. Parse each line as JSON and write one WAV to each given path before exiting.

```json
{"text":"Hello, world.","language":"en","output":"/tmp/example/0.wav"}
{"text":"Next sentence.","language":"en","output":"/tmp/example/1.wav"}
```

## HTTP examples

Copy [speech.py](../voices/speech.py) and either [openai.txt.example](../voices/openai.txt.example) or [elevenlabs.txt.example](../voices/elevenlabs.txt.example) into the user folder. Remove the `.example` suffix. Both use Python 3 with its standard library. On Windows replace `python3` with `python` or the full path to Python. Adjust the base URL, model, voice and languages. The [OpenAI-compatible endpoint](https://platform.openai.com/docs/api-reference/audio/createSpeech) must return WAV. [ElevenLabs](https://elevenlabs.io/docs/api-reference/text-to-speech/convert/) must support 24 kHz PCM for your account.

Supply `OPENAI_API_KEY` or `ELEVENLABS_API_KEY` in the environment only. Unset `OPENAI_API_KEY` for a local server without authentication. The helper sends any configured key to the selected server. Use HTTPS outside localhost. Never put a key in a file, argument, URL, diagnostic or cache. Keep custom programs from printing credentials.

## Troubleshooting

- If a program is missing, check PATH or quote its absolute path. Relative model and helper paths start at the definition folder.
- Return exit code zero and a non-silent RIFF WAV, mono or stereo, PCM 16/24/32-bit or float 32/64-bit. Convert MP3 first. On failure check the sentence, exit code and last stderr lines.
- The engine trims, normalizes and resamples to mono 44.1 kHz. Completed sentences are saved under `cache/voice/` beside the script. Changing the definition, voice, language or spoken text invalidates matching entries. If a model changes in place, change a comment in the definition. Check the rendered timing again after switching voices.
