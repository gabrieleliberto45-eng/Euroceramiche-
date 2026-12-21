#!/usr/bin/env bash
# Prepara l'ambiente per build.py/align.py (idempotente). Uso: bash setup.sh
set -euo pipefail
cd "$(dirname "$0")"
command -v ffmpeg >/dev/null || { apt-get update -qq && apt-get install -y -qq ffmpeg; }
if [ ! -x .venv/bin/python ]; then
  python3 -m venv .venv
  .venv/bin/pip install -q "pillow>=10" "faster-whisper==1.1.0" "av<19" requests
fi
mkdir -p work
echo "setup ok"
# Voce gratuita Piper (usata quando il saldo Higgsfield è sotto 10)
.venv/bin/python -c "import piper" 2>/dev/null || .venv/bin/pip install -q piper-tts
mkdir -p work/piper
for e in onnx onnx.json; do
  [ -s work/piper/it_IT-paola-medium.$e ] || curl -sSL -o work/piper/it_IT-paola-medium.$e \
    "https://huggingface.co/rhasspy/piper-voices/resolve/main/it/it_IT/paola/medium/it_IT-paola-medium.$e"
done
echo "piper ok"
