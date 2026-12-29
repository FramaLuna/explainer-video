#!/bin/bash
# Arma salida/paquetes/video-explicativo-VERSION-SISTEMA: la carpeta de la skill, lista para usar. Despues de compilar y de ./librerias.sh
set -e; cd "$(dirname "$0")"
S=${1:?falta el sistema, por ejemplo linux-x86_64}; X=; [[ $S == windows* ]] && X=.exe
v=$(sed -n 's/^VERSION = "\(.*\)"/\1/p' src/main.flg); P=$PWD/salida/paquetes; n=video-explicativo-$v-$S
T=$(mktemp -d); D=$T/video-explicativo; mkdir -p "$P" "$D/lib" "$D/licencias"
git ls-files SKILL.md README.md LICENSE agents docs lexico.txt biblioteca ejemplos | tar cf - -T - | tar xf - -C "$D"
cp "video$X" "$D/"; find lib -maxdepth 1 -type f -exec cp {} "$D/lib/" \;
cp lib/licencias/* src/letras/*-OFL.txt "$D/licencias/"
if [ -n "$X" ]; then (cd "$T" && { zip -qr "$n.zip" video-explicativo || powershell.exe -NoProfile -Command "Compress-Archive video-explicativo $n.zip"; } && mv "$n.zip" "$P/"); else tar czf "$P/$n.tar.gz" -C "$T" video-explicativo; fi
ls -la "$P"
