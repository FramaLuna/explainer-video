# Changelog

## 1.2.0

- The shorter English and Spanish guides help authors write for the viewer’s level and choose optional techniques when a step is hard to explain. They keep the configured voice and pace by default.
- Animation timing can follow a spoken cue, the end of a paragraph or the next update. The checker still flags layout problems and lets authors decide when the picture should stay still.
- Set colors, title styles and local fonts per scene. The bilingual examples cover cache behavior and binary search, and the drawing library includes transit and time bar helpers.
- Fixed conditional jumps in the drawing interpreter and added a stack limit.

**Español**

- Las guías breves en español e inglés ayudan a adaptar el guion a lo que sabe el espectador. Incluyen técnicas opcionales para aclarar pasos difíciles y conservan la voz y el ritmo configurados.
- Las animaciones se pueden sincronizar con una palabra, el final de un párrafo o la próxima actualización. El revisor avisa sobre problemas de composición y deja a criterio del autor cuándo mantener quieta la imagen.
- Cada escena admite colores, títulos y fuentes locales propios. Hay ejemplos bilingües de caché y búsqueda binaria, y la biblioteca incorpora recursos para animar traslados y barras de tiempo.
- Se corrigieron los saltos condicionales en el intérprete de dibujos y se agregó un límite para la pila.

## 1.1.1

- Fixed a crash on Linux and macOS that could stop a recording with 3D drawings with “Could not read the 3D frame”.

**Español**

Se corrigió un error en Linux y Mac que a veces cortaba la grabación de un video con dibujos en 3D.

## 1.1.0

- Renamed the skill to `explainer-video`.
- Write scripts and drawings in English, Spanish or a mix of both. Both guides, the examples, library listings and diagnostics now work in either language.
- Choose from 31 narration languages and ten voice profiles with `language: en` and `voice: F2`. The default voice is M3. English and Spanish have their own pronunciation dictionaries and number reading.
- Use any text-to-speech program or service as the narrator. A small text file says which command to run, and `voice: name` selects it. `voices/` has examples for Piper, OpenAI-compatible servers and ElevenLabs. See [guide/voices.md](https://github.com/FramaLuna/explainer-video/blob/main/guide/voices.md).
- Built-in narration now uses compatible GPUs on Linux and Apple silicon as well as Windows, with automatic CPU fallback.
- Ask for any length, from a minute to an hour.
- The checker warns when a drawing parameter hides the built-in clock and the script leaves it fixed.
- macOS records with AVFoundation. Linux packages include a standalone FFmpeg encoder and its source. No separate FFmpeg installation is needed to record.

**Español**

La skill ahora se llama `explainer-video`. Podés mezclar español e inglés en guiones y dibujos. Las guías, los ejemplos, la biblioteca y los avisos están en los dos idiomas. Elegí entre 31 idiomas y diez perfiles de voz con `idioma: es` y `voz: F2`. También podés narrar con cualquier otro programa o servicio de voz: lo definís en un archivo de texto y lo elegís con `voz: nombre` (ver [guide/voces.md](https://github.com/FramaLuna/explainer-video/blob/main/guide/voces.md)). Los videos pueden durar lo que pidas, de un minuto a una hora. El revisor avisa si un parámetro oculta el reloj del dibujo y queda fijo. Mac graba con el sistema y Linux trae FFmpeg incluido. En ninguno de los dos hace falta instalar un grabador aparte.

La voz incluida ahora aprovecha las GPU compatibles de Linux y las Mac con chip de Apple, además de Windows. Si falla la GPU, sigue con la CPU.

## 1.0.0

First public release. Create narrated educational videos in Spanish from text scripts, custom 2D and 3D drawings and 51 library drawings. The checker flags overlaps, empty screens and slideshows. Available for Windows x86_64 and for Linux and macOS on x86_64 and arm64. Verify downloads with `SHA256SUMS`.

**Español**

Primera versión pública. Videos educativos narrados en español a partir de un guion, con dibujos propios en 2D y 3D, 51 dibujos de biblioteca y revisión de superposiciones, pantallas vacías y diapositivas. Disponible para Windows x86_64, Linux y macOS en x86_64 y arm64. Verificá la descarga con `SHA256SUMS`.
