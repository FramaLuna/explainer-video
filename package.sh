#!/bin/bash
# Package a release after running libraries.sh and src/build.sh.
set -eo pipefail
cd "$(dirname "$0")"
system=${1:?expected a target such as linux-x86_64}
X=
[[ $system == windows* ]] && X=.exe
version=$(sed -n 's/^VERSION = "\(.*\)"/\1/p' src/main.flg)
out=$PWD/build/packages
archive=explainer-video-$version-$system
stage=$(mktemp -d)
dest=$stage/explainer-video
mkdir -p "$out" "$dest/lib" "$dest/licenses"
git ls-files -z SKILL.md INSTALL.md README.md README.es.md DESIGN.md CHANGELOG.md LICENSE agents docs guide/*.md lang lexicon library voices examples |
    tar cf - --null -T - | tar xf - -C "$dest"
cp "video$X" "$dest/"
find lib -maxdepth 1 -type f -exec cp {} "$dest/lib/" \;
cp lib/licenses/* src/fonts/*-OFL.txt "$dest/licenses/"
if [ -n "$X" ]; then
    (cd "$stage" && { zip -qr "$archive.zip" explainer-video ||
        powershell.exe -NoProfile -Command "Compress-Archive explainer-video $archive.zip"; })
    mv "$stage/$archive.zip" "$out/"
else
    tar czf "$out/$archive.tar.gz" -C "$stage" explainer-video
fi
ls -la "$out"
