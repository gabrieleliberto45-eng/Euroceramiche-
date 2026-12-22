"""Voci -> voice_f.mp3 (silenzio iniziale tolto, 1.08x) + words.json, un solo caricamento del modello. Uso: HF_HUB_CACHE=$PWD/hfcache .venv/bin/python -I align_batch.py work/m/ID ..."""
import json, os, subprocess, sys
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
for d in sys.argv[1:]:
    if os.path.exists(f"{d}/words.json"): continue
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", f"{d}/voice.mp3", "-af", "silenceremove=start_periods=1:start_threshold=-50dB,atempo=1.08", "-q:a", "2", f"{d}/voice_f.mp3"], check=True)
    s, _ = m.transcribe(f"{d}/voice_f.mp3", language="it", word_timestamps=True)
    w = [(x.word.strip(), round(x.start, 2), round(x.end, 2)) for g in s for x in g.words]
    json.dump(w, open(f"{d}/words.json", "w"), ensure_ascii=False); print(d[-5:], w[-1][2], " ".join(x[0] for x in w), flush=True)
