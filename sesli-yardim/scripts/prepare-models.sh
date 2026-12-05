#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p app/src/main/assets app/libs
TMP=$(mktemp -d); trap 'rm -rf "$TMP"' EXIT
curl --fail --location --retry 3 https://alphacephei.com/vosk/models/vosk-model-small-tr-0.3.zip -o "$TMP/asr.zip"
curl --fail --location --retry 3 https://alphacephei.com/vosk/models/vosk-model-spk-0.4.zip -o "$TMP/spk.zip"
curl --fail --location --retry 3 https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/vits-piper-tr_TR-dfki-medium.tar.bz2 -o "$TMP/tts.tar.bz2"
curl --fail --location --retry 3 https://huggingface.co/csukuangfj/sherpa-onnx-libs/resolve/main/android/aar/sherpa-onnx-1.11.2.aar -o "$TMP/sherpa.aar"
unzip -q "$TMP/asr.zip" -d "$TMP"; unzip -q "$TMP/spk.zip" -d "$TMP"; tar -xjf "$TMP/tts.tar.bz2" -C "$TMP"
for d in asr spk tts; do rm -rf "app/src/main/assets/$d"; done
mv "$TMP/vosk-model-small-tr-0.3" app/src/main/assets/asr
mv "$TMP/vosk-model-spk-0.4" app/src/main/assets/spk
mv "$TMP/vits-piper-tr_TR-dfki-medium" app/src/main/assets/tts
mv "$TMP/sherpa.aar" app/libs/sherpa-onnx-1.11.2.aar
unzip -tq app/libs/sherpa-onnx-1.11.2.aar
find app/src/main/assets -type f | sort
