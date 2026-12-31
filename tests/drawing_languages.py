"""Run from the repository root with Python 3.9+ and a built engine.

python tests/drawing_languages.py ./video [path-to-1.0]
Requires the same fonts and TeX tools as the engine's formula examples.
"""
import ast
import re
import shutil
import subprocess
import sys
from pathlib import Path

ENGINE = Path(sys.argv[1]).resolve()
OLD = Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else None
OUT = Path("build/drawing_languages/code")
OUT.mkdir(parents=True, exist_ok=True)
FIXTURES = Path("tests/es")
for asset in ("foto.png", "velero.obj", "velero.mtl", "python/datos.csv", "python/datos.json"):
    shutil.copy(FIXTURES / asset, OUT)

# Translate only native calls, their keywords, and known option literals.
# This deliberately leaves Python variables and data files alone.
names, params, styles, choices = {}, {}, {}, {}
section = ""
for raw in Path("lang/es.txt").read_text(encoding="utf8").splitlines():
    if raw.startswith("["):
        section = raw
    elif " = " in raw and section in ("[drawing]", "[style]", "[choices]", "[colors]"):
        left, right = (re.findall(r"\w+", v) for v in raw.split(" = "))
        if section == "[drawing]":
            names[left[0]] = right[0]
            params[left[0]] = dict(zip(left[1:], right[1:]))
        elif section == "[style]":
            styles[left[0]] = right[0]
        else:
            choices[left[0]] = right[0]
choices["circle"] = names["circle"]
seen = set()


class Spanish(ast.NodeTransformer):
    def visit_Call(self, node):
        if isinstance(node.func, ast.Name) and node.func.id in names:
            key = node.func.id
            seen.add(key)
            for k in node.keywords:
                k.arg = params[key].get(k.arg, styles.get(k.arg, k.arg))
            node.func.id = names[key]
        return self.generic_visit(node)

    def visit_Name(self, node):
        if node.id in ("time", "language", "enter", "exit"):
            node.id = names[node.id]
        return node

    def visit_FunctionDef(self, node):
        if node.name == "draw":
            node.name = names["draw"]
            for arg in node.args.args:
                arg.arg = names.get(arg.arg, arg.arg)
        return self.generic_visit(node)

    def visit_Constant(self, node):
        node.value = choices.get(node.value, node.value)
        return node


def run(engine, *args, error=None):
    result = subprocess.run([engine, *args], stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            encoding="utf8", errors="replace", timeout=45)
    if error:
        assert result.returncode and error in result.stdout and ".py:2:" in result.stdout, result.stdout
    elif result.returncode:
        raise AssertionError((args, result.stdout))


def render(file, engine=ENGINE):
    out = OUT / "frame.png"
    option = "-cuadros" if file.stem.endswith("_es") else "-frames"
    run(engine, file, option, "0", "1", "2", out)
    return out.read_bytes()


def program(name, code):
    path = OUT / (name + ".py")
    path.write_text(code + "\n", encoding="utf8")
    return path


def compare(name, code):
    es = ast.unparse(Spanish().visit(ast.parse(code)))
    english = program(name, code)
    spanish = program(name + "_es", es)
    expected = render(spanish)
    assert render(english) == expected, name
    if OLD:
        assert render(spanish, OLD) == expected, name + " differs from 1.0"


compare("geometry", """
def draw(enter=1, exit=0):
    view(-8,8,-4.5,4.5)
    pts=[(-7,-2),(-6,1),(-4,-1)]
    with group(name='g'), move(1,1), rotate(degrees=20), scale(0.9,1):
        rect(-2,0,2,1,stroke='orange',width=8,alpha=.8,radius=0.2,shadow=10)
        circle(2,1,.8,color=radial('blue','green'),glow=9)
        ellipse(4,1,1,.5,color=gradient('pink','violet',angle=45))
    with clip('circle',0,0,2), opacity(alpha=.7), blur(1):
        line(-3,0,3,0,dash=4,width=12,tip='flat',color='ink')
    arrow(-4,-3,2,-3,tip='arrow',trace=.9)
    arc(-3,2,1,start=30,end=170,color='white')
    sector(6,2,1,30,260,color='gray')
    polygon(points=pts,color='dim',join='bevel')
    path(points=pts,closed=True,smooth=True,stroke='blue',fill='transparent')
    svg('M 1 1 L 2 2 L 3 1 Z',2,-4,scale=1,color='data')
    curve(lambda x: sin(x+time),-7,7,steps=100,color='cache')
    dots(points=pts,r=.2,color='bad')
    segments(points=[(2,1,4,3),(1,-1,5,-2)],color='memory')
    rect(6,-4,1,1,color='thread',alpha=enter-exit)
""")

# Integer labels are locale-independent (fractional separators intentionally differ).
compare("labels", """
def draw():
    text(200,900,'A',size=70,align='left',font='bold')
    text_on([(200,700),(1200,700)],'Path',size=50,align='center')
    a=text_shape('A',size=160,font='bold')
    with move(1300,900): morph(a,text_shape('B',160),.4,color='green')
    rect(200,850,measure('A',size=70,font='bold'),10)
    formula(1400,700,'x^2',size=60)
    image(300,100,600,400,file='foto.png')
    heatmap(1000,100,600,400,matrix=[[1,2],[3,4]],colors=['night','green'],vmin=1,vmax=4,until=4,smooth=False,numbers=True,decimals=0)
""")

compare("motion", """
rows=read('datos.csv')
doc=read_json(file='datos.json')
def draw():
    values=[]
    append(values,get(doc,key='valor',default=0))
    t=phase(time,0,2)
    factors=[smooth(t),sway(t),spring(t),bounce(t),noise(1,2,3),rand(seed=13)]
    for i in range(start=0,stop=6,step=1):
        x=lerp(100,1800,i/6)
        y=200+factors[i]*400+values[0]+rows[0][0]
        c=mix(rgb(250,50,60),hsl(200,70,50),t)
        circle(x,y,px(60,minimum=50),color=ramp(i/6,colors=[c,'blue']))
""")

# Keep transparent materials on separate flat faces. Overlapping translucent
# triangles can round differently between consecutive GPU draws even on 1.0.
compare("solids", """
def draw():
    camera(turn=25,height=20,distance=16,target=(0,0,0),fov=38,background='sky',fog=.02)
    light3(1,2,4,color='blue',power=4)
    floor3(z=-2,size=9)
    axes3(length=2,step=1,numbers=True)
    with move3(-3,0,0), rotate3(degrees=25,axis='x'), scale3(1,1,.8), cut3(axis='y',value=.2,color='pink'):
        box3(0,0,0,1,1,1,material='matte',gloss=.5)
    plane3(2,1,1,1,1,material='glass')
    sphere3(-1,0,0,.7,material='metal')
    cone3(1,0,0,.6,1,material='wood')
    cylinder3(3,0,0,.5,1,material='plastic')
    torus3(0,1,2,.8,.2,material='metal')
    plane3(-2,1,1,1,1,material='water')
    plane3(2,0,-1,1,2,material='matte')
    line3(-4,0,1,4,0,1,width=4)
    arrow3(-4,0,-1,4,0,-1,emit=.4)
    vector3(2,1,1,origin=(1,1,0))
    text3(0,0,3,'Hi',size=44,font='bold')
    x,y=project3(0,0,0)
    circle(x,y,10,color='green')
""")

compare("meshes", """
def draw():
    camera(background='studio',distance=17)
    tube3(points=[(0,0,0),(0,1,1),(1,1,1)],r=.2)
    curve3(lambda t:(t,sin(t),cos(t)),-3,3,n=40)
    surface3(lambda x,y:x*y,-1,1,-1,1,colors=['blue','green'],n=10,grid=True)
    mesh3(vertices=[(1,1,0),(2,2,1),(1,2,0)],faces=[(0,1,2)],colors=['orange'],per_face=True,wireframe=True)
    cubes3(cubes=[(3,0,0),(3,1,1)],side=.6)
    with move3(-3,0,0): model3(file='velero.obj')
""")
missing = set(names) - seen - {"draw", "enter", "exit", "time", "language"}
assert not missing, missing
print(f"Matched {len(seen)} drawing functions")


def check(name, action="", language="en", error=None):
    script = OUT.parent / "test.script"
    script.write_text(f"language: {language}\n# test\nTest.\n    @ drawing d = {name}\n{action}", encoding="utf8")
    run(ENGINE, script, "-check", "-lang", language, error=error)


program("localized", """a=lee(x='datos.csv')
b=read(file='datos.csv')
def dibuja(entra,sale):
    if a!=b or idioma!='es': 1/0
    rect(100,100,200,200,alpha=entra-sale)
""")
check("localized", "        remove d\n", "es")
check("globo avance 0", "        d.avance -> 1\n", "es")
check("globe progress 0", "        d.progress -> 1\n")
check("neuron progress 0", "        flash d.dendritas\n")
check("cell avance 0", "        señala d.mitocondria1\n", "es")

# The 1.0 Python corpus uses a group that only exists between the endpoints.
legacy = sorted((FIXTURES / "python").glob("p??.py"))
assert len(legacy) == 21
for path in [*legacy, FIXTURES / "python/cuarto.py"]:
    shutil.copy(path, OUT)
for path in legacy:
    check(path.stem, "        zoom d.celda, d.celda -> 1 for 1\n", "es")

program("room", "WIDTH=12\ndef double(x): return 2*x")
program("loft", "import room\nWIDTH=room.WIDTH\ndef area(): return room.double(WIDTH)")
program("studio", "from room import *\nsize=double(WIDTH)")
program("voltage", "import membrane\ndef paint(): membrane.membrane(0,0,10)")
program("ship", "def ship(): return 42")
cases = [
    """import loft
def draw():
    if loft.area()!=24: 1/0
    rect(1,2,300,400)""",
    """from studio import *
def draw():
    if size!=24: 1/0
    circle(500,500,100)""",
    """import studio, loft
def draw():
    if studio.size!=loft.area(): 1/0
    line(10,10,500,500)""",
    """import ship
def draw():
    if ship.ship()!=42: 1/0
    text(500,500,'ok')""",
    """import voltage
line=4
range=5
view=6
def draw():
    vista(-8,8,-4.5,4.5)
    voltage.paint()""",
    """time=42
line=3
view=5
text=7
range=9
def draw():
    if time+line+view+text+range!=66: 1/0
    linea(100,200,500,500)""",
    """def draw(time=42):
    line,text,view,range=1,2,3,4
    if time+line+text+view+range!=52: 1/0
    rect(0,0,700,700)""",
    """import camion as truck
def draw():
    view(-8,8,-5,5)
    truck.wheel(0,0,r=2)
    truck.contenedor(1,1,width=4,tono='blue')""",
    """from camion import rueda as wheel
def draw():
    wheel(800,500,200)""",
    """from truck import *
def draw():
    wheel(300,500,100)
    rueda(600,500,100)""",
    """import globo
def draw():
    camera(distance=4)
    globo.globo(0,0,0,radio=1,turn=15)""",
    """def draw():
    opts={'stroke':'blue','ancho':6}
    rect(200,200,500,400,**opts)""",
    """def draw():
    pts=[(50*i,300+80*sin(i)) for i in range(30)]
    path(pts,smooth=True,stroke='orange')""",
    """def draw():
    values=[2,1,3,4]
    for i,v in enumerate(sorted(values, reverse=True)):
        rect(150*i,0,100,100*v,color='pink')""",
    """def draw():
    a={'x':1,'y':2}
    text(500,500,' / '.join(sorted(a.keys())))""",
    """def draw():
    def label(x): return f'{x:.2f}'
    text(700,500,label(time),align='right')""",
    """class Dot:
    def __init__(self,x): self.x=x
    def paint(self): circle(self.x,300,50)
def draw():
    for x in [300,500,700]: Dot(x).paint()""",
    """def draw():
    xs=[0,10,20]
    for i,x in enumerate(xs[::-1]):
        with move(200*i+200,300),rotate(x): rect(0,0,100,70)""",
    """a=read('datos.csv')
b=read_json('datos.json')
def draw():
    if a[0][1]!=20 or b['valor']!=5: 1/0
    rect(0,0,100,200)""",
    """def draw():
    if language!="en" or language!=idioma or time!=tiempo: 1/0
    if measure('Hi')!=mide_texto('Hi'): 1/0
    with group('cell'): text(500,500,language)""",
]
assert len(cases) == 20
for i, code in enumerate(cases):
    check(program(f"quick{i}", code).stem)

for code, en, es in [
    ("circl(0,0,2)", "did you mean circle", "quisiste decir circulo"),
    ("circle(1,2,3,width=4,ancho=5)", "duplicate argument", "argumento repetido"),
    ("text(0,0,'a',font='oops')", "bold", "negrita"),
    ("camera(background='clouds')", "sky", "cielo"),
    ("view(0,0,1,2)", "x0 < x1", "mínimos"),
    ("mesh3([],[[0,1,2]])", "vertex index", "índice"),
    ("rect(1,1,1/0,1)", "division by zero", "división por cero"),
    ("if True pass", "expected ':'", "se esperaba ':'"),
]:
    path = program("error", "def draw():\n    " + code)
    check(path.stem, language="en", error=en)
    check(path.stem, language="es", error=es)
print("Passed 21 drawing fixtures and 20 English programs, plus bilingual errors")
