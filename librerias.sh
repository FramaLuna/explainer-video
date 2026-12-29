#!/bin/bash
# Baja a lib/ las librerias de un sistema: windows-x86_64, linux-x86_64, linux-arm64, macos-arm64 o macos-x86_64. Sin nada, el de esta computadora.
set -e; cd "$(dirname "$0")"
S=${1:-}
if [ -z "$S" ]; then
    case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) S=windows;; Darwin) S=macos;; *) S=linux;; esac
    case "$(uname -m)" in arm64|aarch64) S=$S-arm64;; *) S=$S-x86_64;; esac
fi
D=salida/bajado; mkdir -p $D lib lib/licencias
baja() { # direccion, archivo, sha256
    [ -f "$D/$2" ] || curl -fsSL --retry 3 -o "$D/$2" "$1"
    if command -v sha256sum > /dev/null; then h=$(sha256sum "$D/$2"); else h=$(shasum -a 256 "$D/$2"); fi
    [ "${h%% *}" = "$3" ] || { echo "$2 no es el que tenia que ser: ${h%% *}"; rm -f "$D/$2"; exit 1; }
}
ort() { # sistema segun ONNX Runtime, sha256, archivo, como queda
    n=onnxruntime-$1-1.23.2
    baja https://github.com/microsoft/onnxruntime/releases/download/v1.23.2/$n.tgz $n.tgz $2
    tar xzf $D/$n.tgz -C $D
    cp -L $D/$n/lib/$3 lib/$4; cp $D/$n/LICENSE lib/licencias/onnxruntime.txt; cp $D/$n/ThirdPartyNotices.txt lib/licencias/onnxruntime-terceros.txt
}
wgpu() { # sistema segun wgpu-native, sha256, archivo
    n=wgpu-$1-release
    baja https://github.com/gfx-rs/wgpu-native/releases/download/v29.0.1.1/$n.zip $n.zip $2
    mkdir -p $D/$n && unzip -qo $D/$n.zip -d $D/$n
    cp $D/$n/lib/$3 lib/
    baja https://raw.githubusercontent.com/gfx-rs/wgpu-native/v29.0.1.1/LICENSE.MIT wgpu-MIT.txt "$W" && cp $D/wgpu-MIT.txt lib/licencias/wgpu-native.txt
}
W=c7fea58d1cfe49634cd92e54fc10a9d871f4b275321a4cd8c09e449122caaeb4
case $S in
windows-x86_64)
    baja https://www.nuget.org/api/v2/package/Microsoft.ML.OnnxRuntime.DirectML/1.23.0 ortdml.zip a33ec2382b3c440bab74042a135733bb6e5085f293b908d3997688a58fe307e7
    baja https://www.nuget.org/api/v2/package/Microsoft.AI.DirectML/1.15.4 dml.zip 4e7cb7ddce8cf837a7a75dc029209b520ca0101470fcdf275c1f49736a3615b9
    unzip -qjo $D/ortdml.zip runtimes/win-x64/native/onnxruntime.dll -d lib; unzip -qjo $D/dml.zip bin/x64-win/DirectML.dll -d lib
    unzip -qp $D/ortdml.zip LICENSE > lib/licencias/onnxruntime.txt; unzip -qp $D/ortdml.zip ThirdPartyNotices.txt > lib/licencias/onnxruntime-terceros.txt
    unzip -qp $D/dml.zip LICENSE.txt > lib/licencias/DirectML.txt; unzip -qp $D/dml.zip ThirdPartyNotices.txt > lib/licencias/DirectML-terceros.txt;;
linux-x86_64)
    ort linux-x64 1fa4dcaef22f6f7d5cd81b28c2800414350c10116f5fdd46a2160082551c5f9b libonnxruntime.so.1.23.2 libonnxruntime.so
    wgpu linux-x86_64 95a4d90c071005a98d03eab348beaa6b07e16eb00d1dcdb9f8348f75eb97ec5a libwgpu_native.so;;
linux-arm64)
    ort linux-aarch64 7c63c73560ed76b1fac6cff8204ffe34fe180e70d6582b5332ec094810241e5c libonnxruntime.so.1.23.2 libonnxruntime.so
    wgpu linux-aarch64 015fcdf1dbae82e614a783cc38017e5399ae0927a889fe9b69c9b664bc61b47a libwgpu_native.so;;
macos-arm64)
    ort osx-arm64 b4d513ab2b26f088c66891dbbc1408166708773d7cc4163de7bdca0e9bbb7856 libonnxruntime.1.23.2.dylib libonnxruntime.dylib
    wgpu macos-aarch64 a5797a37b1adf720bcd5dcffb291edbbd5b7b14be0a3874c28e6393a655a7a3e libwgpu_native.dylib;;
macos-x86_64)
    ort osx-x86_64 d10359e16347b57d9959f7e80a225a5b4a66ed7d7e007274a15cae86836485a6 libonnxruntime.1.23.2.dylib libonnxruntime.dylib
    wgpu macos-x86_64 8e2f7378548ddd0e2cf21e7d864dda46e953f0af724855a33778b85ead206d41 libwgpu_native.dylib;;
*) echo "no conozco el sistema $S"; exit 1;;
esac
# Release builds include a separate FFmpeg executable and its complete sources.
# Developers can opt in with BUILD_RECORDER=1 on the target Linux machine.
if [[ $S == linux-* && ${BUILD_RECORDER:-0} == 1 ]]; then
    baja https://ffmpeg.org/releases/ffmpeg-7.1.6.tar.xz ffmpeg-7.1.6.tar.xz d1406dea139dba8b99409d78222272fe25fe30cc5dad7e11c70874f45e4ed17f
    baja https://ftp.debian.org/debian/pool/main/x/x264/x264_0.164.3108+git31e19f9.orig.tar.gz x264-31e19f9.tar.gz 41606cb8e788a7f8c4514290646d4ba5c7bc68d9e1ccd1a73f446a90546913eb
    cp src/recorder-linux.sh "$D/"
    if [ ! -x "$D/ffmpeg" ]; then bash "$D/recorder-linux.sh"; fi
    cp "$D/ffmpeg" lib/
    cp "$D/ffmpeg-GPLv2.txt" "$D/x264-COPYING.txt" lib/licencias/
    tar cf lib/ffmpeg-source.tar -C "$D" ffmpeg-7.1.6.tar.xz x264-31e19f9.tar.gz recorder-linux.sh
fi
echo "lib/ para $S:"; ls -la lib | awk 'NR>1 && $5>1000 {print "  "$5, $9}'
