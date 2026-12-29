#!/bin/bash
# Deja en la skill lo que se usa: el programa, la guia, la biblioteca y los ejemplos. Uso: ./instala.sh [carpeta de skills]
# No borra nada: lo que habia queda en salida/anterior-FECHA.
set -e; cd "$(dirname "$0")"
X=; case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) X=.exe;; esac
src/compila.sh && ./prueba.sh rapida && [ -d lib ] || { echo "no se instalo"; exit 1; }
S="${1:-${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills}"; D="$S/video-explicativo"
mkdir -p "$S" salida
if [ -d "$D" ]; then mv "$D" "salida/anterior-$(date +%Y%m%d-%H%M%S)"; fi
mkdir -p "$D"
git ls-files SKILL.md LICENSE agents lexico.txt biblioteca ejemplos | tar cf - -T - | tar xf - -C "$D"
cp -r lib "$D/" && cp "video$X" "$D/"
ls "$D"
