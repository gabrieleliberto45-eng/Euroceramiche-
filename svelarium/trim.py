"""Accorcia uno Short già fatto SENZA rifare la voce (0 crediti).

Usage: python trim.py SPEC VOICE WORDS KEEP OUTDIR
  KEEP = numeri delle righe di LINES da tenere (1-based, es. "1,2,4,5,9,10").
Scrive in OUTDIR: voice_f.mp3, words.json (tempi spostati) e spec.py (scene rinumerate).
"""
import json, os, re, subprocess, sys, unicodedata, difflib
spec, voice, wpath, keep, out = sys.argv[1:6]
keep = [int(k) for k in keep.split(",")]
ns = {}; exec(open(spec).read(), {"D": ""}, ns)
LINES, HEAD, SI = ns["LINES"], ns["HEAD"], ns.get("SCENE_IMG", {})
norm = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
words = json.load(open(wpath)); wn = [norm(w[0]) for w in words]
starts, pos = [], 0
for _, spoken, _, _ in LINES:  # stessa logica di build.py
    first = norm(spoken.split()[0].split("'")[0]); win = range(pos, min(pos + 40, len(wn)))
    hit = next((i for i in win if wn[i] == first), None)
    if hit is None: hit = next((i for i in win if len(first) >= 3 and wn[i][:3] == first[:3]), None)
    if hit is None:
        two = norm("".join(spoken.split()[:2]))
        sc = [(difflib.SequenceMatcher(None, two, wn[i] + (wn[i + 1] if i + 1 < len(wn) else "")).ratio(), i) for i in win]
        b = max(sc, default=(0, None)); hit = b[1] if b[0] >= .7 else None
    if hit is None: raise SystemExit(f"allineamento fallito: {spoken!r}")
    starts.append(hit); pos = hit + max(1, len(spoken.split()) - 1)
os.makedirs(out, exist_ok=True)
segs, nw, t, filt = [], [], 0.0, []
for n, k in enumerate(keep):
    i = k - 1; a_i = starts[i]; b_i = (starts[i + 1] - 1) if i + 1 < len(starts) else len(words) - 1
    a = max(0.0, words[a_i][1] - 0.06)
    nxt = words[starts[i + 1]][1] - 0.06 if i + 1 < len(starts) else words[b_i][2] + 0.3
    b = min(words[b_i][2] + 0.35, nxt)
    for w in words[a_i:b_i + 1]: nw.append([w[0], round(w[1] - a + t, 3), round(w[2] - a + t, 3)])
    filt.append(f"[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={max(0, b - a - 0.03):.3f}:d=0.03[s{n}]")
    t += b - a
filt.append("".join(f"[s{n}]" for n in range(len(keep))) + f"concat=n={len(keep)}:v=0:a=1[o]")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", voice, "-filter_complex", ";".join(filt), "-map", "[o]",
                "-b:a", "192k", f"{out}/voice_f.mp3"], check=True)
json.dump(nw, open(f"{out}/words.json", "w"), ensure_ascii=False)
# scene rinumerate in ordine di apparizione
old_sc = []; [old_sc.append(LINES[k - 1][0]) for k in keep if LINES[k - 1][0] not in old_sc]
m = {o: j + 1 for j, o in enumerate(old_sc)}
L = [(m[LINES[k - 1][0]],) + tuple(LINES[k - 1][1:]) for k in keep]
txt = "# Versione corta (trim.py) di " + os.path.basename(spec) + f", righe {keep}\n"
txt += "LINES = " + repr(L) + "\nHEAD = " + repr({m[o]: HEAD[o] for o in old_sc})
txt += "\nSCENE_IMG = " + repr({m[o]: SI.get(o, (o, .5, .5)) for o in old_sc})
for key in ("SONG", "TAIL", "HEAD_Y"):
    if key in ns: txt += f"\n{key} = " + repr(ns[key] if key != "HEAD_Y" else {m[o]: v for o, v in ns[key].items() if o in m})
open(f"{out}/spec.py", "w").write(txt + "\n")
print(json.dumps({"durata_voce": round(t, 2), "scene": len(old_sc)}))
