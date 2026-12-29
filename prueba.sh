#!/bin/bash
# Prueba el programa ya compilado. Uso: ./prueba.sh [rapida|video|voz|todo]. Lo que hace queda en salida/prueba/
cd "$(dirname "$0")"; X=; case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) X=.exe;; esac
V=./video$X; T=salida/prueba; que=${1:-todo}; mal=0; bien=0
mkdir -p $T/codigo
ok() { bien=$((bien+1)); }
no() { mal=$((mal+1)); echo "MAL: $1"; echo "$2" | tail -5 | sed 's/^/    /'; [ -n "$GITHUB_ACTIONS" ] && echo "::error::$1: $(echo "$2" | tail -3 | tr '\n' ' ')"; }

rapida() {
    cp src/prueba/python/* $T/codigo/
    for p in src/prueba/python/p*.py; do # Python como lo escribe cualquiera; tambien con BOM
        n=$(basename $p .py)
        printf '# prueba\nUna prueba de dibujo.\n    @ dibujo c = %s\n        acerca c.celda, c.celda -> 1 durante 1\n' $n > $T/caso.guion
        r=$($V $T/caso.guion -revisa 2>&1); c=$?
        if [ $c = 0 ] && ! grep -q "división por cero" <<< "$r"; then ok; else no "$n" "$r"; fi
    done
    while IFS= read -r l; do # los errores y los avisos dicen lo que tienen que decir
        [[ "$l" == \#* || -z "$l" ]] && continue
        patron=${l##* | }; r=${l% | *}; codigo=${r##* | }; acciones=${r% | *}
        if [[ "$acciones" == def* ]]; then
            printf '%b\n' "${acciones%% ==> *}" > $T/codigo/caso.py
            acciones="dibujo d = caso ;; ${acciones##* ==> }"
        fi
        { printf '# prueba\nAlgo.\n    @ '; echo "$acciones" | sed 's/ ;; /\n        /g'; } > $T/caso.guion
        r=$($V $T/caso.guion -revisa 2>&1); c=$?
        if [ $c = "$codigo" ] && grep -qE -- "$patron" <<< "$r"; then ok; else no "$l" "($c) $r"; fi
    done < src/prueba/casos.txt
    for g in ejemplos/*/*.guion src/prueba/dibujo.guion src/prueba/diez.guion; do
        r=$($V $g -revisa 2>&1); c=$?
        if [ $c = 0 ] && grep -q " 0 avisos" <<< "$r"; then ok; else no "$g" "$r"; fi
    done
    r=$($V -biblioteca barco 2>&1); if grep -q "barco(avance" <<< "$r"; then ok; else no "biblioteca" "$r"; fi
}

imagen() { # nombre, parecido minimo, dibujo y sus parametros: contra la de referencia
    local n=$1 minimo=$2 d=$3; shift 3
    r=$($V $d -cuadros 0 1 2 $T/$n.png "$@" 2>&1) || { no "imagen $n" "$r"; return; }
    r=$(ffmpeg -hide_banner -i $T/$n.png -i src/prueba/referencias/$n.png -lavfi "[0]format=gbrp[a];[1]format=gbrp[b];[a][b]ssim" -f null - 2>&1 | grep -o "All:[0-9.]*" | cut -d: -f2)
    if [ -n "$r" ] && awk "BEGIN{exit !($r >= $minimo)}"; then ok; echo "imagen $n: parecido $r"; else no "imagen $n" "parecido ${r:-?}, minimo $minimo"; fi
}

video() {
    imagen trazos 0.985 src/prueba/letras2.py t 0 1
    imagen celula 0.985 biblioteca/celula.py avance 0 1
    imagen mapa 0.985 biblioteca/mundo.py avance 0 1
    imagen motor3 0.96 src/prueba/motor3.py giro 0 120
    imagen materiales3 0.96 src/prueba/materiales3.py
    imagen cubos3 0.96 src/prueba/ventana3.py avance 0.4 1
    for f in "" -ffmpeg; do
        [ -n "$f" ] && [ -z "$X" ] && continue
        r=$($V ejemplos/luz/luz.guion $T/luz$f.mp4 -escena entrada -sin-voz -alto 270 -fps 10 $f 2>&1) || { no "video $f" "$r"; continue; }
        echo "$r" | tail -2
        r=$(ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 $T/luz$f.mp4 2>&1 | tr -d '\r' | tr '\n' ' ')
        if grep -qE "h264,480,270,1[0-9]\." <<< "$r" && grep -qE "aac,1[0-9]\." <<< "$r"; then ok; else no "el mp4 $f" "$r"; fi
    done
}

voz() { # baja la voz si falta, graba y mira que suene
    printf '# voz\nHola, esta es una prueba de la voz.\n    @ texto t = "Hola" grande\n' > $T/voz.guion
    r=$($V $T/voz.guion $T/voz.mp4 -alto 360 -fps 30 2>&1) || { no "voz" "$r"; return; }
    r=$(ffmpeg -hide_banner -i $T/voz.mp4 -af volumedetect -f null - 2>&1 | grep -o "max_volume: [-0-9.]*" | cut -d' ' -f2)
    if [ -n "$r" ] && awk "BEGIN{exit !($r > -20)}"; then ok; echo "voz: pico $r dB"; else no "la voz no suena" "pico $r"; fi
}

case $que in rapida) rapida;; video) video;; voz) voz;; *) rapida; video; voz;; esac
echo "$bien bien, $mal mal"; [ $mal = 0 ]
