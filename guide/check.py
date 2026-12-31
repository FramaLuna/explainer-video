"""Compare guides against the engine vocabulary and run their fenced examples."""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FENCE = re.compile(r"^```(\w*)\n(.*?)^```$", re.M | re.S)


def dictionary():
    pairs = set()
    names = {}
    for line in (ROOT / "lang/es.txt").read_text(encoding="utf8").splitlines():
        if line.startswith("["):
            section = line[1:-1]
            names[section] = set()
        elif line and not line.startswith("#"):
            en, es = line.split("=", 1)
            if "(" in en:
                english = re.findall(r"[\w.]+", en)
                for alias in re.split(r"(?<=\)),", es):
                    spanish = re.findall(r"[\w.]+", alias)
                    pairs.update(zip(english, spanish, strict=True))
                    names[section].add((english[0], spanish[0]))
            else:
                for word in es.split(","):
                    pair = en.strip(), word.strip()
                    pairs.add(pair)
                    names[section].add(pair)
    return pairs, names


# These are example identifiers, paths and placeholders, independent of the engine.
LOCAL = set(zip(
    "script topic sheet scene strip up room progress lamp cell other wall coasts shared type data position size part end row2 row column layer2 life photo customer amount something cue folder down light width turn through flow fast".split(),
    "guion tema hoja escena fila sube sala avance lampara celda otro pared costas cuarto clase datos lugar tamaño parte fin fila2 fila columna capa2 vida foto cliente monto algo marca carpeta baja luz ancho giro entra flujo rapido".split(),
    strict=True,
))


def tokens(code):
    # Ignore translated prose in labels. Keep mathematical expressions and colors.
    code = re.sub(r'("[^"]*")', lambda m: '""' if re.search(r"[A-Za-záéíóú]{2}", m[0]) and
                  not re.search(r"[\\|#()]|^\"(sky|studio|cielo|estudio|orange|naranja|night|noche)\"", m[0])
                  else m[0], code)
    return re.findall(r"(?<!\w)-?[a-zA-Záéíóúñ]\w*(?:-[a-zA-Z]\w*)*|\d+|[^\s]", code)


def compare(en, es):
    if en.startswith("# sample:"):
        assert es.startswith("# muestra:")
        en = en.replace("# sample:", "# muestra:", 1)
    if en.startswith("with move3"):
        for i in (1, 3):
            assert (en.split()[i], es.split()[i]) in names["drawing"]
    if (en, es) in names["files"]:
        return
    for a, b in zip(tokens(en), tokens(es), strict=True):
        if a.startswith("-") and len(a) > 1:
            assert (a, b) in names["options"], (a, b)
        elif a != b:
            assert (a, b) in pairs or (a, b) in LOCAL, (a, b)
    for section, pattern in (
        ("drawing", r"\b([\w.]+)(?=\()"),
        ("pieces", r"(?:^|, |@\w*\s+)(\w+) \w+ = "),
    ):
        for pair in zip(re.findall(pattern, en), re.findall(pattern, es), strict=True):
            if pair[0] in {"str", "events.append", "int", "range", "exp", "cos", "sin", "type"} and section == "drawing":
                assert pair[0] == pair[1]
                continue
            if section == "pieces" and pair == ("type", "clase"):
                continue
            assert pair in names[section] or (section == "drawing" and pair in names["library"]), pair


def read(lang):
    doc = (ROOT / f"guide/{lang}.md").read_text(encoding="utf8")
    assert len(doc.split()) <= 900
    doc += "\n" + (ROOT / f"guide/reference-{lang}.md").read_text(encoding="utf8")
    blocks = FENCE.findall(doc)
    # The getting-started example in the README should run exactly as tested here.
    readme = ROOT / ("README.md" if lang == "en" else "README.es.md")
    demo = FENCE.findall(readme.read_text(encoding="utf8"))
    # The installation prompt also uses a text fence. Match the script beside its drawing.
    drawing = next(i for i, (kind, _) in enumerate(demo) if kind == "python")
    assert demo[drawing - 1:drawing + 1] == [blocks[4], blocks[3]], f"{readme.name} no longer matches the guide"
    plain = FENCE.sub("", doc)
    headings = re.findall(r"^(#+) (.+)", plain, re.M)
    assert re.findall(r"^(\d)\. ", plain, re.M) == list("12345")
    # The action list starts with each verb and its example arguments.
    # Validate these as verbs even if the same name is a drawing function.
    action_list = next(line for line in plain.splitlines() if line.startswith(("`flash x`", "`señala x`")))
    verbs = re.findall(r"`(\w+)[^`]*`", action_list)
    return headings, verbs, re.findall(r"`([^`\n]+)`", plain), blocks


def run(engine, lang, blocks):
    folder = ROOT / "build" / "guides" / lang
    folder.mkdir(parents=True, exist_ok=True)
    en = lang == "en"
    for i, (kind, body) in enumerate(blocks):
        if kind == "python":
            path = folder / (("code/flow.py" if en else "codigo/flujo.py") if i == 0 else
                             ("code/room.py" if en else "codigo/sala.py"))
            path.parent.mkdir(exist_ok=True)
            args = ["-frames" if en else "-cuadros", "0", "4", "6", folder / "strip.png",
                    "progress" if en else "avance", "0", "24", "turn" if en else "giro", "0", "40"]
            if i == 0:
                args = args[:5] + ["t", "0", "6"]
        else:
            path = folder / (f"{i}.script" if en else f"{i}.guion")
            args = ["-check" if en else "-revisa"]
        path.write_text(body, encoding="utf8")
        result = subprocess.run([engine, path, *args], stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        print(result.stdout.decode("utf8", "replace"))
        result.check_returncode()
        if kind == "text":
            assert re.search(rb"\b0 (warnings|avisos)", result.stdout), path


pairs, names = dictionary()
headings, verbs, snippets, blocks = read("en")
titles, actions, examples, translated = read("es")
assert [h[0] for h in headings] == [h[0] for h in titles]
for pair in zip(verbs, actions, strict=True):
    assert pair in names['verbs'], pair
sections = [
    ("Explainer video", "Video explicativo"),
    ("Five steps", "Rápido: cinco pasos"),
    ("What makes a good video", "Qué hace bueno a un video"),
    ("Writing a script", "Cómo se escribe un guion"),
    ("Custom drawings in motion", "Dibujos: lo que quieras, moviéndose"),
    ("Built-in pieces with", "Las piezas hechas:"),
    ("Actions", "Lo que se pide"),
    ("Common problems", "Lo que más falla"),
    ("Further reference", "Lo demás"),
]
assert [(a.split("`")[0].strip(), b.split("`")[0].strip())
        for (_, a), (_, b) in zip(headings, titles, strict=True)] == sections
for en, es in zip(snippets, examples, strict=True):
    if en in {"cube", "sphere", "torus", "cone"}:
        assert (en, es) in names["pieces"]
    if en in {"line3", "plane3", "view", "group", "move3", "scale3", "heatmap"}:
        assert (en, es) in names["drawing"]
    if en.startswith(("# name", "<x", "Kubernetes=")):
        assert es.startswith(("# nombre", "<x", "Kubernetes="))
        continue
    try:
        compare(en.replace("-lang en", "-lang es").replace("/en.txt", "/es.txt"), es)
    except (ValueError, AssertionError) as error:
        raise SystemExit(f"Guide mismatch in `{en}` / `{es}`: {error}")
assert [k for k, _ in blocks] == ["python", "text", "text", "python", "text"]
for (kind, en), (other, es) in zip(blocks, translated, strict=True):
    assert kind == other
    if kind == "python":
        compare(re.sub(r"[ ]*# .*", "", en), re.sub(r"[ ]*# .*", "", es))
    else:
        headers = lambda s: re.findall(r"^(\w+): (\w+)$", s, re.M)
        for (a, value), (b, other_value) in zip(headers(en), headers(es), strict=True):
            assert (a, b) in names["header"]
            assert (value, other_value) == ("en", "es") if a == "language" else value == other_value
        compare("\n".join(re.findall(r"^ +.+", en, re.M)), "\n".join(re.findall(r"^ +.+", es, re.M)))
if len(sys.argv) > 1:
    for lang, data in (("en", blocks), ("es", translated)):
        run(Path(sys.argv[1]).resolve(), lang, data)
print(f"Checked {len(snippets)} paired snippets and {len(blocks)} pairs of examples.")
