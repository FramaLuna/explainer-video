# Changelog

## 1.1.0

- The skill is now `explainer-video`. Move the old `video-explicativo` folder out of your skills directory before installing the new [release](https://github.com/FramaLuna/explainer-video/releases/latest). The source installer backs it up automatically.
- Write scripts and drawings in English, Spanish or a mix of both. Both guides, the examples, library listings and diagnostics now work in either language.
- Choose from 31 narration languages and ten voice profiles with `language: en` and `voice: F2`. The default voice is M3. English and Spanish have their own pronunciation dictionaries and number reading.
- The checker warns when a drawing parameter hides the built-in clock and the script leaves it fixed.
- macOS records with AVFoundation. Linux packages include a standalone FFmpeg encoder and its source. No separate FFmpeg installation is needed to record.

**Español**

La skill ahora se llama `explainer-video`. Antes de instalar, mové la carpeta anterior `video-explicativo` fuera de las skills. El instalador del repositorio la guarda automáticamente. Podés mezclar español e inglés en guiones y dibujos. Las guías, los ejemplos, la biblioteca y los avisos están en los dos idiomas. Elegí entre 31 idiomas y diez perfiles de voz con `idioma: es` y `voz: F2`. El revisor avisa si un parámetro oculta el reloj del dibujo y queda fijo. Mac graba con el sistema y Linux trae FFmpeg incluido. En ninguno de los dos hace falta instalar un grabador aparte.

## 1.0.0

First public release. Create narrated educational videos in Spanish from text scripts, custom 2D and 3D drawings and 51 library drawings. The checker flags overlaps, empty screens and slideshows. Available for Windows x86_64 and for Linux and macOS on x86_64 and arm64. Verify downloads with `SHA256SUMS`.

**Español**

Primera versión pública. Videos educativos narrados en español a partir de un guion, con dibujos propios en 2D y 3D, 51 dibujos de biblioteca y revisión de superposiciones, pantallas vacías y diapositivas. Disponible para Windows x86_64, Linux y macOS en x86_64 y arm64. Verificá la descarga con `SHA256SUMS`.
