# Video explicativo

Una skill para agentes de IA (Claude Code, Codex y otros) que hace **videos educativos narrados, con animaciones propias en 2D y 3D**, al estilo de 3Blue1Brown. Le pedís *"haceme un video que explique por qué hay mareas"* y te entrega un MP4 con voz y subtítulos.

![Contenedores, una neurona, la luz en una sala y engranajes, animados](docs/muestra.webp)

No junta fotos ni usa Manim: el agente escribe un guion y unos programitas cortos que dibujan, y un motor propio, hecho en [Flag](https://github.com/FramaLuna/flag-lang), los anima al ritmo de la voz. Un video de dos o tres minutos se dibuja en menos de un minuto, a 1080p y 60 cuadros por segundo, en Windows con una GTX 1070.

## Instalar

1. Bajá el archivo de tu sistema de [Releases](https://github.com/FramaLuna/video-explicativo/releases/latest) y descomprimilo. Queda una carpeta `video-explicativo`.
2. Ponela en la carpeta de skills de tu agente:
   - Claude Code: `~/.claude/skills/`
   - Codex: `~/.codex/skills/`
3. Pedile un video: *"explicame con un video cómo funciona un motor"*.

La primera vez baja la voz (400 MB). Lo demás que puede hacer falta:

| | Windows | Mac | Linux |
|---|---|---|---|
| Grabar el video | nada | `brew install ffmpeg` | `sudo apt install ffmpeg` |
| Fórmulas (opcional) | [MiKTeX](https://miktex.org/download) | `brew install --cask mactex-no-gui` | `sudo apt install texlive-latex-extra dvisvgm` |
| Dibujos 3D | nada | nada | un controlador de Vulkan; sin placa, `sudo apt install mesa-vulkan-drivers` |

La voz usa la placa de video en Windows si es compatible con DirectX 12; si no, el procesador, igual que en Mac y Linux. En un Mac con Intel, `brew` tarda mucho en armar `ffmpeg`: conviene [uno ya compilado](https://evermeet.cx/ffmpeg/).

En Mac el programa no está firmado. Si el sistema no lo deja abrir: `xattr -dr com.apple.quarantine ~/.claude/skills/video-explicativo`.

## Cómo se ve un video por dentro

El guion dice qué se escucha y qué se mueve con cada palabra:

```
La luz entra {entra}por la ventana y avanza columna por columna, hasta pasar por debajo de {lamp}la lámpara.
    @ dibujo s = sala avance 0
    @entra s.avance -> 24 durante 4 lineal
    @lamp señala s.lampara, mientras s.giro -> 40 durante 3
```

Y el dibujo es un programa que se escribe como Python:

```python
luz = [[exp(-((y - 9 + x * 0.3) ** 2) / 6) for x in range(24)] for y in range(14)]

def dibuja(avance=0, giro=0):
    vista(0, 24, 0, 14)
    mapa(0, 0, 24, 14, luz, colores=["noche", "naranja", "#ffe9b0"], hasta=avance)
    with grupo("lampara"), mueve(20, 11), gira(giro):
        circulo(0, 0, 0.6, color="#ffe9b0", brillo=30)
```

La guía completa, que es lo que lee el agente, está en [SKILL.md](SKILL.md). También se puede usar a mano:

```
video tema.guion -revisa                  errores y avisos, al instante
video tema.guion tema.mp4 -hoja hoja.png  el video, y una lámina que lo resume
video -biblioteca                         los dibujos que ya vienen
```

![Cuadros de cinco videos](docs/videos.jpg)

## La biblioteca

51 dibujos animados con parámetros, para usar directo o adentro de otro:

![Los dibujos de la biblioteca](docs/biblioteca.jpg)

## Compilar

Hace falta `flagc` 0.9.0 de [Flag](https://github.com/FramaLuna/flag-lang/releases) y un compilador de C.

```sh
./librerias.sh                      # ONNX Runtime y, en Linux y Mac, wgpu-native
FLAGC=/ruta/a/flagc src/compila.sh  # deja ./video
./prueba.sh                         # necesita ffmpeg
./instala.sh                        # lo copia a ~/.claude/skills
```

La dirección del proyecto está en [DISENO.md](DISENO.md).

## Licencias

El código es [MIT](LICENSE). La voz es [Supertonic 3](https://huggingface.co/Supertone/supertonic-3), de Supertone, con licencia OpenRAIL-M, que pone condiciones de uso: se baja de su sitio y no viene en este repositorio. Las letras son Source Sans Pro (Adobe) y Cascadia Mono (Microsoft), con licencia OFL. Las costas de los mapas son de [Natural Earth](https://www.naturalearthdata.com), de dominio público. Los paquetes incluyen [ONNX Runtime](https://github.com/microsoft/onnxruntime), DirectML en Windows y [wgpu-native](https://github.com/gfx-rs/wgpu-native) en Linux y Mac; sus licencias están en `licencias/`.
