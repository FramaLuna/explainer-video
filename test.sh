#!/bin/bash
# Test a built engine. Usage: ./test.sh [quick|video|voice|voices|all]. Outputs go to build/tests/.
cd "$(dirname "$0")"; X=; case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) X=.exe;; esac
V=${VIDEO:-./video$X}; T=${TEST_DIR:-build/tests}; suite=${1:-all}; failed=0; passed=0
mkdir -p $T/codigo
ok() { passed=$((passed+1)); }
no() { failed=$((failed+1)); echo "FAIL: $1"; echo "$2" | tail -5 | sed 's/^/    /'; [ -n "$GITHUB_ACTIONS" ] && echo "::error::$1: $(echo "$2" | tail -3 | tr '\n' ' ')"; }

quick() {
    cp tests/es/python/* $T/codigo/
    for p in tests/es/python/p*.py; do # Ordinary Python idioms, including files with a BOM
        n=$(basename $p .py)
        printf '# prueba\nUna prueba de dibujo.\n    @ dibujo c = %s\n        acerca c.celda, c.celda -> 1 durante 1\n' $n > $T/case.guion
        r=$("$V" $T/case.guion -revisa 2>&1); c=$?
        if [ $c = 0 ] && ! grep -q "división por cero" <<< "$r"; then ok; else no "$n" "$r"; fi
    done
    if [ -n "$X" ]; then python_cmd=python; else python_cmd=python3; fi
    r=$("$python_cmd" tests/bilingual.py "$V" --cases 2>&1) && ok || no "bilingual diagnostics" "$r"
    for g in examples/*/*.guion examples/*/*.script tests/es/dibujo.guion tests/es/diez.guion; do
        r=$("$V" "$g" -check 2>&1); c=$?
        if [ $c = 0 ] && grep -Eq " 0 (avisos|warnings)" <<< "$r"; then ok; else no "$g" "$r"; fi
    done
    r=$("$V" -lang es -biblioteca barco 2>&1); if grep -q "barco(avance" <<< "$r"; then ok; else no "library (es)" "$r"; fi
    r=$("$V" -lang en -library ship 2>&1); if grep -q "ship(progress" <<< "$r"; then ok; else no "library (en)" "$r"; fi
}

image() { # Compare a drawing against a reference image at the given SSIM threshold.
    local n=$1 minimum=$2 d=$3; shift 3
    r=$("$V" $d -frames 0 1 2 $T/$n.png "$@" 2>&1) || { no "image $n" "$r"; return; }
    r=$(ffmpeg -hide_banner -i $T/$n.png -i tests/references/$n.png -lavfi "[0]format=gbrp[a];[1]format=gbrp[b];[a][b]ssim" -f null - 2>&1 | grep -o "All:[0-9.]*" | cut -d: -f2)
    if [ -n "$r" ] && awk "BEGIN{exit !($r >= $minimum)}"; then ok; echo "image $n: similarity $r"; else no "image $n" "similarity ${r:-?}, minimum $minimum"; fi
}

video() {
    image strokes 0.985 tests/es/letras2.py t 0 1
    image cell 0.985 library/cell.py progress 0 1
    image map 0.985 library/world.py progress 0 1
    image engine3 0.96 tests/es/motor3.py giro 0 120
    image materials3 0.96 tests/es/materiales3.py
    image cubes3 0.96 tests/es/ventana3.py avance 0.4 1
    for f in "" -ffmpeg; do
        [ -n "$f" ] && [ -z "$X" ] && continue
        r=$("$V" examples/light/luz.guion $T/light$f.mp4 -escena entrada -sin-voz -alto 270 -fps 10 $f 2>&1) || { no "video $f" "$r"; continue; }
        echo "$r" | tail -2
        r=$(ffprobe -v error -show_entries stream=codec_name,width,height,duration -of csv=p=0 $T/light$f.mp4 2>&1 | tr -d '\r' | tr '\n' ' ')
        if grep -qE "h264,480,270,1[0-9]\." <<< "$r" && grep -qE "aac,1[0-9]\." <<< "$r"; then ok; else no "MP4 $f" "$r"; fi
    done
    # Four threads share one 3D device. Repeat to catch lost readback callbacks.
    for k in 1 2 3 4; do
        r=$("$V" examples/circles/circles.script $T/threads3.mp4 -scene edge -no-voice -height 90 -fps 6 -threads 4 2>&1) || break
    done
    if [ -n "$r" ] && grep -q "frames encoded" <<< "$r"; then ok; else no "3D with four threads" "$r"; fi
}

voice() { # Fetch the voice if missing and check for audible output.
    local dir
    dir=$(mktemp -d "$T/voice-XXXXXXXX") || { no "voice directory" "$T"; return; }
    printf 'idioma: es\nvoz: M3\n# voz\nHola, esta es una prueba de la voz. Hay tres frases. Esta es la última.\n    @ texto t = "Hola" grande\n' > "$dir/voice.guion"
    r=$("$V" "$dir/voice.guion" "$dir/voice.mp4" -alto 360 -fps 30 -hilos 1 2>&1) || { no "voice" "$r"; return; }
    echo "$r" | grep 'voz: '
    if [[ "$r" != *"voz: 3 "* ]]; then no "missing device report" "$r"; return; fi
    if [ "$VIDEO_VOICE_CPU" = 1 ] && [[ "$r" != *"(CPU)"* ]]; then no "forced CPU" "$r"; return; fi
    r=$(ffmpeg -hide_banner -i "$dir/voice.mp4" -af volumedetect -f null - 2>&1 | grep -o "max_volume: [-0-9.]*" | cut -d' ' -f2)
    if [ -n "$r" ] && awk "BEGIN{exit !($r > -20)}"; then ok; echo "voice: peak $r dB"; else no "silent narration" "peak $r"; fi
}

voices() {
    local python_cmd=python3
    [ -n "$X" ] && python_cmd=python
    r=$("$python_cmd" tests/voices.py "$V" 2>&1) && ok || no "custom voices" "$r"
    r=$("$python_cmd" tests/voices.py "$V" --http 2>&1) && ok || no "HTTP voices" "$r"
}

case $suite in
    quick) quick;;
    video) video;;
    voice) voice;;
    voices) voices;;
    all) quick; video; voices; voice;;
    *) echo "Usage: ./test.sh [quick|video|voice|voices|all]" >&2; exit 2;;
esac
echo "$passed passed, $failed failed"; [ $failed = 0 ]
