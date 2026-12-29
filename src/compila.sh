#!/bin/bash
# deja ../video (o video.exe); con -check solo revisa. FLAGC dice donde esta el compilador: https://github.com/FramaLuna/flag-lang/releases
cd "$(dirname "$0")"; export NO_COLOR=1 CC="${CC:-gcc}"
X=; case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) X=.exe;; esac
F="$FLAGC"
[ -n "$F" ] || F=$(ls "$LOCALAPPDATA"/Programs/flag/flag-0.9.0-*/bin/flagc.exe 2>/dev/null | tail -1)
[ -n "$F" ] || F=$(command -v flagc) || { echo "falta flagc 0.9.0: bajalo de https://github.com/FramaLuna/flag-lang/releases y pone FLAGC=ruta"; exit 1; }
set -o pipefail
"$F" "$@" maquina.flg dibujo.flg trazos.flg mundo3.flg $(ls wgpu.flg 2>/dev/null) dibujo3.flg dibujo2.flg lienzo.flg letras.flg escena.flg cuentas.flg tex.flg espacio.flg ort.flg voz.flg guion.flg piezas.flg mp4.flg mp4_windows.flg main.flg -o "${SALIDA:-../video$X}" 2>&1 | head -14
