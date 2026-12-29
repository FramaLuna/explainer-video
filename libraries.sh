#!/bin/bash
# Download runtime dependencies to lib/ for windows-x86_64, linux-x86_64, linux-arm64, macos-arm64 or macos-x86_64. Default to the host.
set -e; cd "$(dirname "$0")"
S=${1:-}
if [ -z "$S" ]; then
    case "$(uname -s)" in MINGW*|MSYS*|CYGWIN*) S=windows;; Darwin) S=macos;; *) S=linux;; esac
    case "$(uname -m)" in arm64|aarch64) S=$S-arm64;; *) S=$S-x86_64;; esac
fi
D=build/downloads; mkdir -p $D lib lib/licenses
download() { # URL, filename, sha256
    [ -f "$D/$2" ] || curl -fsSL --retry 3 -o "$D/$2" "$1"
    if command -v sha256sum > /dev/null; then h=$(sha256sum "$D/$2"); else h=$(shasum -a 256 "$D/$2"); fi
    [ "${h%% *}" = "$3" ] || { echo "$2 checksum mismatch: ${h%% *}"; rm -f "$D/$2"; exit 1; }
}
ort() { # platform, version, checksum, library, destination, license prefix
    local n=onnxruntime-$1-$2
    download https://github.com/microsoft/onnxruntime/releases/download/v$2/$n.tgz $n.tgz "$3"
    tar xzf "$D/$n.tgz" -C "$D"
    cp "$D/$n/lib/$4" "lib/$5"
    cp "$D/$n/LICENSE" "lib/licenses/$6.txt"
    cp "$D/$n/ThirdPartyNotices.txt" "lib/licenses/$6-third-party.txt"
}
voice_gpu() { # The wheel contains standalone native libraries. Python is not needed.
    local wheel=onnxruntime_ep_webgpu-0.6.0-py3-none-$1.whl
    download "https://files.pythonhosted.org/packages/$2/$wheel" "$wheel" "$3"
    unzip -qjo "$D/$wheel" "onnxruntime_ep_webgpu/$4" -d lib
    unzip -qp "$D/$wheel" '*/licenses/LICENSE' > lib/licenses/webgpu.txt
    unzip -qp "$D/$wheel" '*/licenses/ThirdPartyNotices.txt' > lib/licenses/webgpu-third-party.txt # includes Dawn
}
wgpu() { # wgpu-native platform, sha256, filename
    n=wgpu-$1-release
    download https://github.com/gfx-rs/wgpu-native/releases/download/v29.0.1.1/$n.zip $n.zip $2
    mkdir -p $D/$n && unzip -qo $D/$n.zip -d $D/$n
    cp $D/$n/lib/$3 lib/
    download https://raw.githubusercontent.com/gfx-rs/wgpu-native/v29.0.1.1/LICENSE.MIT wgpu-MIT.txt "$W" && cp $D/wgpu-MIT.txt lib/licenses/wgpu-native.txt
}
W=c7fea58d1cfe49634cd92e54fc10a9d871f4b275321a4cd8c09e449122caaeb4
case $S in
windows-x86_64)
    download https://www.nuget.org/api/v2/package/Microsoft.ML.OnnxRuntime.DirectML/1.23.0 ortdml.zip a33ec2382b3c440bab74042a135733bb6e5085f293b908d3997688a58fe307e7
    download https://www.nuget.org/api/v2/package/Microsoft.AI.DirectML/1.15.4 dml.zip 4e7cb7ddce8cf837a7a75dc029209b520ca0101470fcdf275c1f49736a3615b9
    unzip -qjo $D/ortdml.zip runtimes/win-x64/native/onnxruntime.dll -d lib; unzip -qjo $D/dml.zip bin/x64-win/DirectML.dll -d lib
    unzip -qp $D/ortdml.zip LICENSE > lib/licenses/onnxruntime.txt; unzip -qp $D/ortdml.zip ThirdPartyNotices.txt > lib/licenses/onnxruntime-third-party.txt
    unzip -qp $D/dml.zip LICENSE.txt > lib/licenses/DirectML.txt; unzip -qp $D/dml.zip ThirdPartyNotices.txt > lib/licenses/DirectML-third-party.txt;;
linux-x86_64)
    ort linux-x64 1.32.0 bb169b7e374731730d2ae406fb39de7be4b315f413a9132efe896261c31bb503 libonnxruntime.so.1.32.0 libonnxruntime.so onnxruntime
    voice_gpu manylinux_2_28_x86_64 98/57/656e7b4071d754674fc9f749bcd9dc0229efc685b084ca71932a34d7cad4 791d991f2779ae23cdd273d4689413e798080cfa4b736012ec53da8cd14a7c79 libonnxruntime_providers_webgpu.so
    wgpu linux-x86_64 95a4d90c071005a98d03eab348beaa6b07e16eb00d1dcdb9f8348f75eb97ec5a libwgpu_native.so;;
linux-arm64)
    ort linux-aarch64 1.32.0 81a46251dd90da4122f4b9ceb4433f836fbc79ee1eddffca7c09033af81a1939 libonnxruntime.so.1.32.0 libonnxruntime.so onnxruntime
    voice_gpu manylinux_2_28_aarch64 0b/03/9386f307447c5805774f8a870bd1eb0e853db0848a3213d419e17f6f113c 974d8d2cdc280bdb962ef19a306e5bd98ed17bfdfd40c8f540010fb48283740a libonnxruntime_providers_webgpu.so
    wgpu linux-aarch64 015fcdf1dbae82e614a783cc38017e5399ae0927a889fe9b69c9b664bc61b47a libwgpu_native.so;;
macos-arm64)
    ort osx-arm64 1.23.2 b4d513ab2b26f088c66891dbbc1408166708773d7cc4163de7bdca0e9bbb7856 libonnxruntime.1.23.2.dylib libonnxruntime.dylib onnxruntime
    # Preserve the macOS 13.4 CPU runtime. The GPU runtime needs macOS 14.
    ort osx-arm64 1.32.0 8ddca23f532b9d4fbb279ba9b08dab6c0ac94fdc9aec2eb44a1db7049216c043 libonnxruntime.1.32.0.dylib libonnxruntime_gpu.dylib onnxruntime-gpu
    voice_gpu macosx_14_0_universal2 b7/36/87398c782af00f7f49efbff0b2e17f650b22788939e9b440a3e576ff73db a4cb7f57f74dcebf6b420413dbc6c7624fa8153ff546dbff2a21109935274cc5 libonnxruntime_providers_webgpu.dylib
    wgpu macos-aarch64 a5797a37b1adf720bcd5dcffb291edbbd5b7b14be0a3874c28e6393a655a7a3e libwgpu_native.dylib;;
macos-x86_64)
    ort osx-x86_64 1.23.2 d10359e16347b57d9959f7e80a225a5b4a66ed7d7e007274a15cae86836485a6 libonnxruntime.1.23.2.dylib libonnxruntime.dylib onnxruntime
    wgpu macos-x86_64 8e2f7378548ddd0e2cf21e7d864dda46e953f0af724855a33778b85ead206d41 libwgpu_native.dylib;;
*) echo "unknown system $S"; exit 1;;
esac
# Release builds include a separate FFmpeg executable and its complete sources.
# Developers can opt in with BUILD_RECORDER=1 on the target Linux machine.
if [[ $S == linux-* && ${BUILD_RECORDER:-0} == 1 ]]; then
    download https://ffmpeg.org/releases/ffmpeg-7.1.6.tar.xz ffmpeg-7.1.6.tar.xz d1406dea139dba8b99409d78222272fe25fe30cc5dad7e11c70874f45e4ed17f
    download https://ftp.debian.org/debian/pool/main/x/x264/x264_0.164.3108+git31e19f9.orig.tar.gz x264-31e19f9.tar.gz 41606cb8e788a7f8c4514290646d4ba5c7bc68d9e1ccd1a73f446a90546913eb
    cp src/recorder-linux.sh "$D/"
    if [ ! -x "$D/ffmpeg" ]; then bash "$D/recorder-linux.sh"; fi
    cp "$D/ffmpeg" lib/
    cp "$D/ffmpeg-GPLv2.txt" "$D/x264-COPYING.txt" lib/licenses/
    tar cf lib/ffmpeg-source.tar -C "$D" ffmpeg-7.1.6.tar.xz x264-31e19f9.tar.gz recorder-linux.sh
fi
echo "lib/ for $S:"; ls -la lib | awk 'NR>1 && $5>1000 {print "  "$5, $9}'
