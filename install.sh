#!/bin/bash
# Build, test and install into a skills directory. Preserve both previous names.
set -eo pipefail
skills=${1:-${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills}
mkdir -p "$skills"
skills=$(cd "$skills" && pwd -P)
cd "$(dirname "$0")"
case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) X=.exe;; *) X=;; esac
[ -d lib/licencias ] || { echo "Run ./libraries.sh first." >&2; exit 1; }
src/build.sh
./test.sh quick
mkdir -p salida
stage=$(mktemp -d "$PWD/salida/install-XXXXXXXX")
mkdir "$stage/explainer-video"
git ls-files -z SKILL.md LICENSE agents guide/*.md lang lexicon lexico.txt library examples |
    tar cf - --null -T - | tar xf - -C "$stage/explainer-video"
cp -R lib "video$X" "$stage/explainer-video/"
backup=$(mktemp -d "$PWD/salida/previous-XXXXXXXX")
for name in explainer-video video-explicativo; do
    old=$skills/$name
    if [ -d "$old" ] || [ -L "$old" ]; then
        echo "Saving $old in $backup"
        mv "$old" "$backup/"
    fi
done
mv "$stage/explainer-video" "$skills/"
echo "Installed $skills/explainer-video"
