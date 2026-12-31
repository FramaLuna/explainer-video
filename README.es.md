[English](README.md)

# Video explicativo

Una skill para agentes de IA (Claude Code, Codex y otros que admiten skills). Con ella, tu IA te arma rápido un video narrado para explicarte algo, con gráficos y animaciones hechos para tu pregunta, así no tenés que leer la respuesta como texto. El video puede durar lo que pidas, desde un minuto hasta una hora. Recibís un MP4 con animaciones en 2D y 3D y un archivo de subtítulos.

- «Explicame con un video por qué hay dos mareas altas por día».
- «Explicame con un video por qué este código es lento».
- «Mostrame cómo funciona esta parte de mi proyecto».
- «Haceme un video de una hora que me enseñe paso a paso cómo funcionan las redes neuronales».

![Escenas animadas de contenedores, una neurona, luz en una sala y engranajes](docs/muestra.webp)

## Instalar

Pegá esto en tu agente de IA (ver [INSTALL.md](INSTALL.md)):

```text
Instalá la skill explainer-video de https://github.com/FramaLuna/explainer-video siguiendo su INSTALL.md.
```

Después hacele una pregunta, por ejemplo: *«¿Me mostrás con un video en qué parte tarda más mi programa?»*.

También podés instalarla a mano: bajá el paquete para tu sistema y procesador desde [Releases](https://github.com/FramaLuna/explainer-video/releases/latest), descomprimilo y poné la carpeta `explainer-video` en `~/.claude/skills/` (Claude Code) o `~/.codex/skills/` (Codex). En Mac el ejecutable no está firmado; si el sistema lo bloquea, verificá el archivo con el `SHA256SUMS` de la versión y usá **Abrir de todos modos** en Privacidad y seguridad si confiás en el ejecutable.

### Voz y sistemas

La voz integrada (Supertonic 3) viene por defecto y no requiere configuración. La primera vez baja unos 400 MB y admite 31 idiomas y diez voces. Usa la placa de video si puede y, si no, el procesador. Los paquetes ya traen todo lo necesario para grabar el MP4.

También podés usar cualquier otro programa o servicio de voz, incluso para idiomas que la voz integrada no tiene. Un archivo de texto simple le indica al motor qué programa ejecutar sin recompilarlo, y si usás solo voces propias no hace falta la descarga de 400 MB. Pedile a tu agente que configure una (por ejemplo, *«Usá Piper para la narración»*) o seguí [guide/voces.md](guide/voces.md); en [voices/](voices/) hay ejemplos listos para copiar de Piper (gratis, corre en tu computadora), servidores compatibles con la API de voz de OpenAI y ElevenLabs.

| | Windows | Mac | Linux |
|---|---|---|---|
| Grabar el video | Media Foundation | AVFoundation (macOS 11+) | FFmpeg mínimo incluido |
| Fórmulas (opcional) | [MiKTeX](https://miktex.org/download) | `brew install --cask mactex-no-gui` | `sudo apt install texlive-latex-extra dvisvgm` |
| Dibujos 3D | placa de video | placa de video | placa de video con controlador de Vulkan, o `sudo apt install mesa-vulkan-drivers` para usar el procesador |
| Voz integrada | placa de video, o procesador | placa de video en Mac con chip de Apple y macOS 14+, o procesador con macOS 13.4+ | placa de video con controlador de Vulkan, o procesador |

## Cómo funciona

El agente escribe un guion en texto plano y programas de dibujo en un subconjunto de Python. Un motor hecho en [Flag](https://github.com/FramaLuna/flag-lang) dibuja y anima todo al ritmo de la voz. En una PC con Windows y una GTX 1070, genera dos o tres minutos de video a 1080p y 60 cuadros por segundo en menos de un minuto.

![Cuadros de cinco videos: engranajes, una neurona, contenedores, pixeles y círculos](docs/videos.jpg)

El guion ata cada movimiento a las palabras que se escuchan (`luz.guion`):

```text
idioma: es

# luz | Luz en movimiento

La luz entra {entra}por la ventana y avanza columna por columna, hasta pasar por debajo de {lamp}la lámpara y hacer que gire.
    @ dibujo s = sala avance 0
    @entra s.avance -> 24 durante 4 lineal
    @lamp señala s.lampara, mientras s.giro -> 40 durante 3
```

El dibujo va junto al guion en `codigo/sala.py` y corre directo en el motor:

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

Para probarlo a mano, corré el ejecutable desde la carpeta de la skill con la ruta a tu guion:

```sh
./video luz.guion -revisa
./video luz.guion luz.mp4 -hoja hoja.png
./video -biblioteca
```

Poné `idioma: es` para narrar en español u otro código admitido, como `pt` para portugués. Si no indicás una voz, el motor usa la que tengas configurada o M3 a 0,9× por defecto. Podés elegir otra voz integrada (`F1`–`F5` y `M1`–`M5`) o una propia como `voz: piper`. Con `-ffmpeg` le das prioridad al FFmpeg instalado en tu sistema. La [referencia técnica](guide/reference-es.md) explica el lenguaje, y en [ejemplos](examples/) hay archivos `.guion` en español y `.script` en inglés.

## Biblioteca de dibujos

Los guiones pueden usar cualquiera de los 53 dibujos animados incluidos o importarlos dentro de un dibujo propio.

![Los dibujos de la biblioteca con sus nombres](docs/biblioteca.jpg)

## Compilar desde el código fuente

Necesitás `flagc` 0.9.0 de [Flag](https://github.com/FramaLuna/flag-lang/releases) y un compilador de C. Las pruebas usan Python 3.10 o posterior, y la suite completa usa FFmpeg y ffprobe para revisar la salida. En Linux, las compilaciones locales usan el FFmpeg del sistema; si querés compilar también el grabador de los paquetes, instalá make, pkg-config y NASM y corré `BUILD_RECORDER=1 ./libraries.sh`.

```sh
./libraries.sh
export FLAGC=/ruta/a/flagc
src/build.sh
./test.sh
python3 guide/check.py ./video
./install.sh                     # o ./install.sh ~/.codex/skills
```

`./install.sh` instala en Claude Code por defecto y guarda una copia de la instalación anterior en `build/`. El diseño del motor está en [DESIGN.md](DESIGN.md) y los cambios por versión en [CHANGELOG.md](CHANGELOG.md).

## Licencias

El motor es [MIT](LICENSE). La voz es [Supertonic 3](https://huggingface.co/Supertone/supertonic-3), de Supertone, bajo OpenRAIL-M, que pone condiciones de uso: se baja aparte y no viene en este repositorio. Las tipografías son Source Sans Pro (Adobe) y Cascadia Mono (Microsoft), bajo licencia OFL. Las costas de los mapas son de [Natural Earth](https://www.naturalearthdata.com), de dominio público.

Los paquetes incluyen [ONNX Runtime](https://github.com/microsoft/onnxruntime), DirectML en Windows y [wgpu-native](https://github.com/gfx-rs/wgpu-native) en Linux y Mac. En Linux se suma un ejecutable independiente de FFmpeg con x264 bajo la GPL, junto con su código fuente y las instrucciones de compilación en `lib/ffmpeg-source.tar`. Las licencias de terceros están en `licenses/`.
