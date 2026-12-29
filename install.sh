#!/bin/bash
# Build, test and install into a skills directory. Back up an existing installation.
set -eo pipefail
skills=${1:-${CLAUDE_CONFIG_DIR:-$HOME/.claude}/skills}
mkdir -p "$skills"
skills=$(cd "$skills" && pwd -P)
cd "$(dirname "$0")"
case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) X=.exe;; *) X=;; esac
[ -d lib/licenses ] || { echo "Run ./libraries.sh first." >&2; exit 1; }
src/build.sh
./test.sh quick
mkdir -p build
stage=$(mktemp -d "$PWD/build/install-XXXXXXXX")
mkdir "$stage/explainer-video"
git ls-files -z SKILL.md LICENSE agents guide/*.md lang lexicon library voices examples |
    tar cf - --null -T - | tar xf - -C "$stage/explainer-video"
cp -R lib "video$X" "$stage/explainer-video/"
old=$skills/explainer-video
if [ -d "$old" ] || [ -L "$old" ]; then
    backup=$(mktemp -d "$PWD/build/previous-XXXXXXXX")
    echo "Saving $old in $backup"
    mv "$old" "$backup/"
fi
mv "$stage/explainer-video" "$skills/"
echo "Installed $skills/explainer-video"
