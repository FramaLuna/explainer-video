#!/bin/bash
# Test a built engine. Usage: ./test.sh [quick|video|voice|all]. Outputs go to salida/prueba/.
cd "$(dirname "$0")"; X=; case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) X=.exe;; esac
V=${VIDEO:-./video$X}; T=${TEST_DIR:-salida/prueba}; suite=${1:-all}; failed=0; passed=0
mkdir -p $T/codigo
ok() { passed=$((passed+1)); }
no() { failed=$((failed+1)); echo "FAIL: $1"; echo "$2" | tail -5 | sed 's/^/    /'; [ -n "$GITHUB_ACTIONS" ] && echo "::error::$1: $(echo "$2" | tail -3 | tr '\n' ' ')"; }

quick() {
    cp src/prueba/python/* $T/codigo/
    for p in src/prueba/python/p*.py; do # Ordinary Python idioms, including files with a BOM
        n=$(basename $p .py)
        printf '# prueba\nUna prueba de dibujo.\n    @ dibujo c = %s\n        acerca c.celda, c.celda -> 1 durante 1\n' $n > $T/caso.guion
        r=$("$V" $T/caso.guion -revisa 2>&1); c=$?
        if [ $c = 0 ] && ! grep -q "división por cero" <<< "$r"; then ok; else no "$n" "$r"; fi
    done
    if [ -n "$X" ]; then python_cmd=python; else python_cmd=python3; fi
    r=$("$python_cmd" src/prueba/bilingual.py "$V" --cases 2>&1) && ok || no "bilingual diagnostics" "$r"
    for g in examples/*/*.guion examples/*/*.script src/prueba/dibujo.guion src/prueba/diez.guion; do
        r=$("$V" "$g" -check 2>&1); c=$?
        if [ $c = 0 ] && grep -Eq " 0 (avisos|warnings)" <<< "$r"; then ok; else no "$g" "$r"; fi
    done
    r=$("$V" -lang es -biblioteca barco 2>&1); if grep -q "barco(avance" <<< "$r"; then ok; else no "library (es)" "$r"; fi
    r=$("$V" -lang en -library ship 2>&1); if grep -q "ship(progress" <<< "$r"; then ok; else no "library (en)" "$r"; fi
}

image() { # Compare a drawing against a reference image at the given SSIM threshold.
    local n=$1 minimum=$2 d=$3; shift 3
    r=$("$V" $d -frames 0 1 2 $T/$n.png "$@" 2>&1) || { no "image $n" "$r"; return; }
    r=$(ffmpeg -hide_banner -i $T/$n.png -i src/prueba/referencias/$n.png -lavfi "[0]format=gbrp[a];[1]format=gbrp[b];[a][b]ssim" -f null - 2>&1 | grep -o "All:[0-9.]*" | cut -d: -f2)
    if [ -n "$r" ] && awk "BEGIN{exit !($r >= $minimum)}"; then ok; echo "image $n: similarity $r"; else no "image $n" "similarity ${r:-?}, minimum $minimum"; fi
}

video() {
    image trazos 0.985 src/prueba/letras2.py t 0 1
    image celula 0.985 library/cell.py progress 0 1
    image mapa 0.985 library/world.py progress 0 1
    image motor3 0.96 src/prueba/motor3.py giro 0 120
    image materiales3 0.96 src/prueba/materiales3.py
    image cubos3 0.96 src/prueba/ventana3.py avance 0.4 1
    for f in "" -ffmpeg; do
        [ -n "$f" ] && [ -z "$X" ] && continue
        r=$("$V" examples/light/luz.guion $T/luz$f.mp4 -escena entrada -sin-voz -alto 270 -fps 10 $f 2>&1) || { no "video $f" "$r"; continue; }
        echo "$r" | tail -2
        r=$(ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 $T/luz$f.mp4 2>&1 | tr -d '\r' | tr '\n' ' ')
        if grep -qE "h264,480,270,1[0-9]\." <<< "$r" && grep -qE "aac,1[0-9]\." <<< "$r"; then ok; else no "MP4 $f" "$r"; fi
    done
}

voice() { # Fetch the voice if missing and check for audible output.
    printf '# voz\nHola, esta es una prueba de la voz.\n    @ texto t = "Hola" grande\n' > $T/voz.guion
    r=$("$V" $T/voz.guion $T/voz.mp4 -alto 360 -fps 30 2>&1) || { no "voz" "$r"; return; }
    r=$(ffmpeg -hide_banner -i $T/voz.mp4 -af volumedetect -f null - 2>&1 | grep -o "max_volume: [-0-9.]*" | cut -d' ' -f2)
    if [ -n "$r" ] && awk "BEGIN{exit !($r > -20)}"; then ok; echo "voice: peak $r dB"; else no "silent narration" "peak $r"; fi
}

case $suite in
    quick|rapida) quick;;
    video) video;;
    voice|voz) voice;;
    all|todo) quick; video; voice;;
    *) echo "Usage: ./test.sh [quick|video|voice|all]" >&2; exit 2;;
esac
echo "$passed passed, $failed failed"; [ $failed = 0 ]
