[English](README.md)

# Video explicativo

Con esta skill, tu IA te responde con un video narrado en vez de darte un texto largo para leer. Los gráficos y las animaciones están hechos para tu pregunta. Pedilo del largo que quieras, desde un resumen de un minuto hasta una clase de una hora.

- «Explicame con un video por qué hay dos mareas altas por día».
- «Explicame con un video por qué este código es lento».
- «Mostrame cómo funciona esta parte de mi proyecto».
- «Haceme un video de una hora que me enseñe paso a paso cómo funcionan las redes neuronales».

![Contenedores, una neurona, la luz en una sala y engranajes, animados](docs/muestra.webp)

Funciona con Claude Code, Codex y otros agentes que admiten skills. Recibís un MP4 con animaciones en 2D y 3D y un archivo de subtítulos.

El agente escribe un guion y unos programas cortos para dibujar. Un motor propio hecho en [Flag](https://github.com/FramaLuna/flag-lang) anima los dibujos al ritmo de la voz. Un video de dos o tres minutos se dibuja en menos de un minuto, a 1080p y 60 cuadros por segundo, en Windows con una GTX 1070.

## Instalar

1. Bajá el archivo de tu sistema de [Releases](https://github.com/FramaLuna/explainer-video/releases/latest) y descomprimilo. Elegí el paquete con el ejecutable. Queda una carpeta `explainer-video`.
2. Si ya tenés `video-explicativo` o `explainer-video`, mové la versión anterior fuera de la carpeta de skills de tu agente. Dejá solo la nueva en esa carpeta.
   - Claude Code: `~/.claude/skills/`
   - Codex: `~/.codex/skills/`
3. Hacé una pregunta, por ejemplo *«¿Me mostrás con un video en qué parte tarda más mi programa?»*.

El modelo de voz admite 31 idiomas y diez perfiles. Se descarga la primera vez (unos 400 MB). Los paquetes incluyen todo lo necesario para grabar el MP4.

| | Windows | Mac | Linux |
|---|---|---|---|
| Grabar el video | Media Foundation | AVFoundation (macOS 11+) | FFmpeg mínimo incluido |
| Fórmulas (opcional) | [MiKTeX](https://miktex.org/download) | `brew install --cask mactex-no-gui` | `sudo apt install texlive-latex-extra dvisvgm` |
| Dibujos 3D | nada | nada | un controlador de Vulkan; sin placa, `sudo apt install mesa-vulkan-drivers` |

La voz usa la placa de video en Windows si es compatible con DirectX 12; si no, el procesador, igual que en Mac y Linux.

En Mac el programa no está firmado. Si el sistema lo bloquea, verificá la descarga con `SHA256SUMS` de la versión y usá **Abrir de todos modos** en Privacidad y seguridad si confiás en el ejecutable.

## Cómo se ve un video por dentro

El guion dice qué se escucha y qué se mueve con cada palabra. Guardalo como `luz.guion`.

```text
idioma: es

# luz | Luz en movimiento

La luz entra {entra}por la ventana y avanza columna por columna, hasta pasar por debajo de {lamp}la lámpara y hacer que gire.
    @ dibujo s = sala avance 0
    @entra s.avance -> 24 durante 4 lineal
    @lamp señala s.lampara, mientras s.giro -> 40 durante 3
```

Guardá el dibujo en `codigo/sala.py` junto al guion. El motor ejecuta un subconjunto de Python.

```python
# codigo/sala.py
ancho = 24
luz = [[exp(-((y - 9 + x * 0.3) ** 2) / 6) for x in range(ancho)] for y in range(14)]   # afuera de dibuja corre una vez

def dibuja(avance=0, giro=0):            # esto corre en cada cuadro; los parámetros los mueve el guion
    vista(0, 24, 0, 14)                  # mis medidas, con y para arriba; entra entero sin deformarse
    mapa(0, 0, 24, 14, luz, colores=["noche", "naranja", "#ffe9b0"], hasta=avance)
    with grupo("lampara"), mueve(20, 11), gira(giro):
        circulo(0, 0, 0.6, color="#ffe9b0", brillo=30)
        flecha(0, 0, 0, -3, color="naranja", ancho=6)
    texto(12, 13.1, f"columna {int(avance)}", tam=34)
```

La [guía en español](guide/es.md) explica el lenguaje y los cinco pasos. Para probarlo a mano, corré el ejecutable desde la carpeta de la skill con las rutas a tus archivos.

```sh
./video luz.guion -revisa
./video luz.guion luz.mp4 -hoja hoja.png
./video -biblioteca
```

Usá `idioma: es` para narrar en español u otro código admitido como `pt`. Con `voz: F2` podés elegir entre F1–F5 y M1–M5. Por defecto se usa M3. Con `-ffmpeg` le das prioridad al FFmpeg instalado. Los [ejemplos](examples/) traen un `.guion` en español y un `.script` en inglés.

![Cuadros de cinco videos](docs/videos.jpg)

## La biblioteca

51 dibujos animados con parámetros, para usar directo o adentro de otro:

![Los dibujos de la biblioteca](docs/biblioteca.jpg)

## Compilar

Hace falta `flagc` 0.9.0 de [Flag](https://github.com/FramaLuna/flag-lang/releases) y un compilador de C.

Las pruebas usan Python 3.10 o posterior. La suite completa usa FFmpeg y ffprobe para revisar el resultado. En Linux, las compilaciones locales usan el FFmpeg del sistema. Si querés compilar también el grabador de la versión distribuida, instalá make, pkg-config y NASM y ejecutá `BUILD_RECORDER=1 ./libraries.sh`.

```sh
./libraries.sh
export FLAGC=/ruta/a/flagc
src/build.sh
./test.sh
python3 guide/check.py ./video
./install.sh                     # o ./install.sh ~/.codex/skills
```

El instalador usa Claude Code por defecto y guarda las versiones anteriores de ambos nombres en `salida/`. El diseño está en [DESIGN.md](DESIGN.md) y las novedades en [CHANGELOG.md](CHANGELOG.md).

## Licencias

El código es [MIT](LICENSE). La voz es [Supertonic 3](https://huggingface.co/Supertone/supertonic-3), de Supertone, con licencia OpenRAIL-M, que pone condiciones de uso: se baja de su sitio y no viene en este repositorio. Las letras son Source Sans Pro (Adobe) y Cascadia Mono (Microsoft), con licencia OFL. Las costas de los mapas son de [Natural Earth](https://www.naturalearthdata.com), de dominio público. Los paquetes incluyen [ONNX Runtime](https://github.com/microsoft/onnxruntime), DirectML en Windows y [wgpu-native](https://github.com/gfx-rs/wgpu-native) en Linux y Mac; sus licencias están en `licencias/`. En Linux se incluye además un ejecutable independiente de FFmpeg con x264 bajo la GPL, con el código fuente y las instrucciones de compilación en `lib/ffmpeg-source.tar`.
