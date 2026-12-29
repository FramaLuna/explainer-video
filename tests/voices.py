"""Offline integration tests. Run with python3 tests/voices.py ./video."""
from http.server import BaseHTTPRequestHandler, HTTPServer
import json
import math
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
from tempfile import TemporaryDirectory
from threading import Thread
import wave

sys.dont_write_bytecode = True
from fake_voice import tone

VIDEO = Path(sys.argv[1]).resolve()
ROOT = Path(__file__).resolve().parents[1]
TEXT = '¿Cómo estás? "a b" \\\" café\n東京 {language} {output} $(echo test) & | %PATH% \\'


def run(*args, ok=True):
    p = subprocess.run([VIDEO, "-lang", "en", *args], cwd=work, env=env,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=45)
    result = p.stdout.decode("utf8", errors="replace")
    assert (p.returncode == 0) == ok, (args, p.returncode, result)
    return result


def define(name, mode, languages="en es cy"):
    args = {"arg": "{output} {language} text={text}", "file": "{output} {language} {text_file}",
            "stdin": "{output} {language}", "jobs": "{jobs}"}[mode]
    cmd = f'"{sys.executable}" -I "{ROOT / "tests/fake_voice.py"}" {mode} {args}'
    (voices / f"{name}.txt").write_text(
        f"# test\nabout: Demo\nlanguages: {languages}\nparallel: 2\nsecrets: FAKE_SECRET\ncommand: {cmd}\n", encoding="utf8")


def calls():
    return [json.loads(x.read_text(encoding="utf8")) for x in sorted(log.iterdir())]


def check_wave():
    with wave.open(str(work / "out.wav")) as w:
        assert w.getparams()[:3] == (1, 2, 44100)
        n = w.getnframes()
        assert abs(n - 22050) < 3, n
        samples = struct.unpack(f"<{n}h", w.readframes(n))
    crossings = sum(a <= 0 < b for a, b in zip(samples, samples[1:]))
    assert abs(crossings * 2 - 440) <= 2, crossings
    assert 4000 < max(samples) < 6500
    # The fake 96 kHz voice also has a louder 30 kHz tone. Its alias would be 14.1 kHz.
    alias = sum(x * math.sin(2 * math.pi * i * 14100 / 44100) for i, x in enumerate(samples))
    assert abs(alias) / n < 2


def selection():
    for mode in ("arg", "file", "stdin", "jobs"):
        define(mode, mode)
    (work / "voices").mkdir()
    shutil.copy(voices / "arg.txt", work / "voices/unsafe.txt")
    listing = run("-voices")
    assert "F1" in listing and "M5" in listing and "Demo" in listing and "unsafe" not in listing
    assert "Supertonic" in run("-voces")
    script.write_text("voice: unsafe\nlanguage: en\n# one\nHello.\n", encoding="utf8")
    assert "unsafe.txt" in run(script, "-check", ok=False)
    run(script, "-voice", "jobs", "-check")
    run(script, "-voice", "../unsafe", "-check", ok=False)
    env["VIDEO_VOICE"] = "jobs"
    script.write_text("language: cy\n# one\nHelo.\n", encoding="utf8")
    run(script, "-check")
    assert "cy" in run(script, "-voice", "M3", "-check", ok=False)
    script.write_text("voz: F1\nidioma: cy\n# one\nHelo.\n", encoding="utf8")
    run(script, "-check", ok=False)
    run(script, "-voz", "jobs", "-revisa")
    assert not log.exists()
    for mode in ("arg", "file", "stdin", "jobs"):
        text = TEXT * (100 if mode != "arg" else 1)
        run("-proba-voz", mode, "out.wav", text)
        assert calls()[-1][0]["text"] == text
        check_wave()
    for fmt, rate, channels, size in [
            ("pcm16", 16000, 1, 0), ("pcm24", 48000, 2, 100), ("pcm32", 44100, 1, 0xffffffff),
            ("float32", 96000, 2, 0), ("float64", 32000, 1, 0), ("ext24", 24000, 2, 0)]:
        run("-try-voice", "stdin", "out.wav", f"format {fmt} {rate} {channels} {size}")
        check_wave()
    for problem in ("silent", "empty", "missing", "invalid", "exit"):
        error = run("-try-voice", "stdin", "out.wav", "error " + problem, ok=False)
        assert "not-a-real-key" not in error
        for part in ("stdin", "exit code " + ("17" if problem == "exit" else "0"),
                     "error " + problem, "last diagnostic"):
            assert part in error, error


def narration():
    (work / "lexicon.txt").write_text("Foo=bar\n", encoding="utf8")
    script.write_text("language: en\nvoice: jobs\n# one\nFoo 2. {next}Hello.\n"
                      "    @ wait 1.5\n    @next text t = \"Hi\"\n", encoding="utf8")
    render = (script, "out.mp4", "-threads", "1", "-height", "180", "-fps", "10")
    count = len(calls())
    report = run(*render)
    assert len(calls()) == count + 1
    assert [j["text"] for j in calls()[-1]] == ["bar two.", "Hello."]
    # Two half-second clips, 420 ms gap, 40 ms lead in, action starts 100 ms early.
    assert "0.6 s late for {next}" in report, report
    srt = (work / "out.srt").read_text(encoding="utf8")
    assert "00:00:00,960 --> 00:00:01,420" in srt and "Foo 2." in srt, srt
    run(*render)
    assert len(calls()) == count + 1
    define("jobs", "jobs", "es en")
    run(*render)
    assert len(calls()) == count + 2
    run(*render, "-voice", "file")
    assert len(calls()) == count + 4
    assert len(list((work / "cache/voice").glob("*.i16"))) == 6
    script.write_text("language: es\n# one\nHola 2. error exit.\n    @ wait 1\n", encoding="utf8")
    run(*render, ok=False)
    assert calls()[-1][0]["text"] == "Hola dos."
    run(*render, ok=False)
    assert len(calls()[-1]) == 1 and calls()[-1][0]["text"] == "error exit."
    assert not (work / "models").exists()


def piper_batch():
    # A stand-in for the piper package that counts how often the model loads.
    (voices / "piper.py").write_text(
        "from fake_voice import tone\nimport io, wave\n"
        "class PiperVoice:\n"
        "    @classmethod\n    def load(cls, model):\n"
        "        open('loads', 'a').write(model + ' ')\n        return cls()\n"
        "    def synthesize_wav(self, text, wav):\n"
        "        with wave.open(io.BytesIO(tone())) as source:\n"
        "            wav.setparams(source.getparams())\n"
        "            wav.writeframes(source.readframes(source.getnframes()))\n", encoding="utf8")
    shutil.copy(ROOT / "voices/piper_batch.py", voices)
    env.update(PYTHONPATH=str(ROOT / "tests"), PYTHONDONTWRITEBYTECODE="1")
    (voices / "batch.txt").write_text(
        f'languages: en\ncommand: "{sys.executable}" piper_batch.py demo.onnx {{jobs}}\n', encoding="utf8")
    script.write_text("language: en\n# one\nFirst one. Second one. Third one.\n    @ wait 1\n", encoding="utf8")
    assert "3 sentences" in run(script, "out.mp4", "-voice", "batch", "-height", "180", "-fps", "10")
    assert (voices / "loads").read_text() == "demo.onnx "


def http_examples():
    requests = []

    class Handler(BaseHTTPRequestHandler):
        def log_message(self, *args):
            pass

        def do_POST(self):
            body = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            requests.append((self.path, body, self.headers))
            self.send_response(200)
            self.end_headers()
            self.wfile.write(tone() if self.path.endswith("/speech") else tone(rate=24000)[-24000:])
            # ElevenLabs returns little-endian mono PCM.

    with HTTPServer(("127.0.0.1", 0), Handler) as server:
        shutil.copy(ROOT / "voices/speech.py", voices)
        env.update(OPENAI_API_KEY="test-openai", ELEVENLABS_API_KEY="test-eleven")
        for provider, domain in [("openai", "api.openai.com"), ("elevenlabs", "api.elevenlabs.io")]:
            example = (ROOT / f"voices/{provider}.txt.example").read_text(encoding="utf8")
            local = example.replace("python3", f'"{sys.executable}"').replace(
                "https://" + domain, f"http://127.0.0.1:{server.server_port}")
            assert "https:" not in local
            (voices / f"{provider}.txt").write_text(local, encoding="utf8")
            server.timeout = 10
            thread = Thread(target=server.handle_request, daemon=True)
            thread.start()
            run("-try-voice", provider, "out.wav", TEXT)
            thread.join()
            path, body, headers = requests[-1]
            assert headers["Content-Type"] == "application/json"
            if provider == "openai":
                assert path == "/v1/audio/speech" and headers["Authorization"] == "Bearer test-openai"
                assert body == dict(voice="coral", model="gpt-4o-mini-tts", response_format="wav", input=TEXT)
            else:
                assert path == "/v1/text-to-speech/JBFqnCBsd6RMkjVDRZzb?output_format=pcm_24000"
                assert body == dict(model_id="eleven_multilingual_v2", text=TEXT)
                assert headers["xi-api-key"] == "test-eleven"
            check_wave()


with TemporaryDirectory() as folder:
    work = Path(folder)
    voices = work / "trusted voices"
    voices.mkdir()
    script = work / "demo.script"
    log = voices / "calls"
    env = dict(os.environ, VIDEO_VOICE_DIR=str(work / "models"), VIDEO_VOICES_DIR=str(voices),
               VIDEO_VOICE="M3", FAKE_SECRET="not-a-real-key")
    if "--http" in sys.argv:
        http_examples()
    else:
        selection()
        narration()
        piper_batch()
print("Voice checks passed")
