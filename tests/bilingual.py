"""Run from the repository root with python tests/bilingual.py ./video."""
from pathlib import Path
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
VIDEO = Path(sys.argv[1]).resolve()


def cases(folder, language, filename, stem):
    code = folder / ("code" if language == "en" else "codigo")
    code.mkdir(exist_ok=True)
    script = folder / (stem + ".guion")
    for line in (HERE / filename).read_text(encoding="utf8").splitlines():
        if not line or line.startswith("#"):
            continue
        actions, status, pattern = line.rsplit(" | ", 2)
        if actions.startswith("def"):
            source, actions = actions.split(" ==> ")
            (code / (stem + ".py")).write_text(source.replace("\\n", "\n"), encoding="utf8")
            verb = "drawing" if language == "en" else "dibujo"
            actions = f"{verb} d = {stem} ;; {actions}"
        script.write_text("# test\nA.\n    @ " + actions.replace(" ;; ", "\n        ") + "\n", encoding="utf8")
        result = subprocess.run([VIDEO, script, "-check", "-lang", language],
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf8", timeout=15)
        if result.returncode != int(status) or not re.search(pattern, result.stdout):
            raise AssertionError((line, result.returncode, result.stdout))


def cues(folder):
    for until, following, end in [("until", "next", "end"), ("hasta", "siguiente", "fin")]:
        script = folder / "timing.script"
        for target, status in [("arrive", 0), ("absent", 1), ("start", 1)]:
            script.write_text(f"""language: en
# timing
One two three four {{start}}five six seven eight {{arrive}}nine ten eleven.
    @ drawing g = ship progress 0, g.progress -> 0.3 {until} {following} linear
    @start g.progress -> 0.6 {until} {target} linear
    @arrive g.progress -> 1 {until} {end} linear
""", encoding="utf8")
            result = subprocess.run([VIDEO, script, "-check"], capture_output=True, timeout=10)
            assert result.returncode == status, result
            if not status:
                assert b"0 warnings" in result.stdout, result


def continuous(folder):
    # An unrelated cue and a paragraph gap must not stop the first track.
    (folder / "code" / "track.py").write_text("""def draw(t=0, other=0):
    view(0, 16, 0, 9)
    rect(t, 3, 2, 3, color="orange")
""", encoding="utf8")
    script = folder / "timing.script"
    body = """language: en
# motion
One two three {other}four five six seven eight nine ten.
    @ drawing g = track fullscreen
    @ g.t -> 7
    @other g.other -> 1

One two three {again}four five six seven eight nine ten.
    @again g.t -> 14
"""
    durations = []
    for moving in (True, False):
        script.write_text(body if moving else re.sub(r"^    @.*?g\..*$", "", body, flags=re.M),
                          encoding="utf8")
        out = subprocess.check_output([VIDEO, script, "-check"], encoding="utf8", timeout=10)
        durations.append(re.search(r"motion  ([0-9.]+) s", out)[1])
        if moving:
            assert int(re.search(r"motion (\d+)%", out)[1]) > 80, out
    assert durations[0] == durations[1], durations


def pacing(folder):
    script = folder / "timing.script"
    target = folder / "blocked.mp4"
    sheet = folder / "review.png"
    script.write_text("""language: en
# frozen
A.
    @ drawing g = track fullscreen
    wait 12
""", encoding="utf8")
    result = subprocess.run([VIDEO, script, target, "-no-voice", "-sheet", sheet],
                            capture_output=True, timeout=15)
    assert result.returncode and b"Render stopped" in result.stdout + result.stderr, result
    assert sheet.exists() and not target.exists()
    for hold in ("hold", "pausa"):
        script.write_text(f"""language: en
# reading
A.
    @ drawing g = track fullscreen
    g.t -> 7 for 3 linear
    {hold} 3
    g.t -> 14 for 3 linear
""", encoding="utf8")
        out = subprocess.check_output([VIDEO, script, "-check"], timeout=10)
        assert b"0 warnings" in out, out
    script.write_text("language: en\n# bursts\n" + "\n".join(
        "One two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen.\n"
        + ("    @ drawing g = track fullscreen, " if i == 0 else "    @ ")
        + f"g.t -> {value} for 3 linear\n" for i, value in enumerate([12, 1, 14])), encoding="utf8")
    out = subprocess.check_output([VIDEO, script, "-check"], timeout=10)
    assert b"Motion stops early" in out, out


def styles(folder):
    # The same glyph ids must use the current scene's font on review sheets.
    import shutil
    shutil.copy(HERE.parent / "src/fonts/CascadiaMono.ttf", folder / "Custom Font.ttf")
    for lang, headers in [
        ("en", ("background", "palette", "title", "font", "bold center accent")),
        ("es", ("fondo", "paleta", "titulo", "fuente", "negrita centro acento")),
    ]:
        bg, palette, title, font, options = headers
        script = folder / (lang + ".script")
        script.write_text(f"""language: en
{bg}: #121116
{palette}: #ffb454 #49bca4
{title}: 42 {options}
# a | Example
A first scene with a title.
    @ text t = "Example"
# b | Hidden
{bg}: #fefefe #eeeedd
{font}: sans "Custom Font.ttf"
{title}: 0
Second scene.
    @ text t = "Example"
# c
Back to the first style.
    @ text t = "Example"
""", encoding="utf8")
        subprocess.run([VIDEO, script, "-check", "-sheet", folder / (lang + ".png")],
                       check=True, timeout=15, stdout=subprocess.DEVNULL)
    assert (folder / "en.png").read_bytes() == (folder / "es.png").read_bytes()


def pixels(folder):
    images = []
    for lang in ("en", "es"):
        sheet = folder / lang
        subprocess.run([VIDEO, HERE / "es" / ("all-en.script" if lang == "en" else "all-es.guion"), "-sheets", sheet, "-threads", "1"],
                       check=True, timeout=45, stdout=subprocess.DEVNULL)
        images.append([p.read_bytes() for p in sorted(sheet.glob("*.png"))])
    assert images[0] and images[0] == images[1], "The preview sheets differ"


def still_frame(folder):
    script = folder / "still.guion"
    script.write_text('# still\nA.\n    @ text t = "A"\n        wait 3\n', encoding="utf8")
    for lang, thread in (("en", "1 thread"), ("es", "1 hilo")):
        video = folder / f"still-{lang}.mp4"
        result = subprocess.run([VIDEO, script, video, "-lang", lang, "-no-voice", "-height", "180",
                                 "-fps", "1", "-threads", "1"], check=True, timeout=20,
                                stdout=subprocess.PIPE, encoding="utf8")
        assert re.search(r"\b" + thread + r"\b", result.stdout), result.stdout
        assert video.stat().st_size > 0


with tempfile.TemporaryDirectory() as temp:
    folder = Path(temp)
    cases(folder, "es", "es/cases.txt", "caso")
    cases(folder, "en", "cases.txt", "case")
    cues(folder)
    continuous(folder)
    pacing(folder)
    print("Both sets of diagnostics passed")
    if "--cases" not in sys.argv:
        styles(folder)
        still_frame(folder)
        pixels(folder)
        print("English and Spanish sheets match byte for byte")
