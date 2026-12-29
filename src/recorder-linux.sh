#!/bin/bash
# Build the standalone GPL encoder. Rebuild offline by running this script
# alongside the two source archives shipped with the executable.
set -eu
cd "$(dirname "$0")"
root=$PWD
work=$(mktemp -d)
mkdir "$work/x264" "$work/ffmpeg"
tar xzf x264-31e19f9.tar.gz -C "$work/x264" --strip-components=1
tar xJf ffmpeg-7.1.6.tar.xz -C "$work/ffmpeg" --strip-components=1
cd "$work/x264"
./configure --prefix="$work/local" --disable-cli --enable-static --disable-opencl --bit-depth=8 --chroma-format=420 --enable-pic
make -j"${JOBS:-1}" install-lib-static
cd "$work/ffmpeg"
PKG_CONFIG_PATH="$work/local/lib/pkgconfig" ./configure \
    --disable-autodetect --disable-everything --disable-doc --disable-debug \
    --disable-network --disable-ffprobe --disable-ffplay --disable-avdevice \
    --enable-gpl --enable-libx264 --enable-encoder=libx264,aac \
    --enable-decoder=rawvideo,pcm_s16le --enable-demuxer=matroska \
    --enable-muxer=mp4 --enable-protocol=file,pipe --enable-filter=scale,aresample
make -j"${JOBS:-1}" ffmpeg
cp ffmpeg "$root/ffmpeg"
cp COPYING.GPLv2 "$root/ffmpeg-GPLv2.txt"
cp "$work/x264/COPYING" "$root/x264-COPYING.txt"
