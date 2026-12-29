#!/bin/bash
# Build ../video or ../video.exe. Set FLAGC to override the compiler, or pass -check to skip code generation.
cd "$(dirname "$0")"; export NO_COLOR=1 CC="${CC:-gcc}"
X=; case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) X=.exe;; esac
F="$FLAGC"
[ -n "$F" ] || F=$(ls "$LOCALAPPDATA"/Programs/flag/flag-0.9.0-*/bin/flagc.exe 2>/dev/null | tail -1)
[ -n "$F" ] || F=$(command -v flagc) || { echo "Download flagc 0.9.0 from https://github.com/FramaLuna/flag-lang/releases and set FLAGC to its path"; exit 1; }
set -o pipefail
"$F" "$@" *.flg -o "${OUTPUT:-${SALIDA:-../video$X}}" 2>&1 | head -14
