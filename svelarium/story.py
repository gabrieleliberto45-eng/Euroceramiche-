"""Storie horror a scelta A/B (canale nuovo "The Rules at 3:33", inglese). Uso: .venv/bin/python story.py [--frames]
Cartella work/st1: voice.mp3, words0.json (tempi parole), iNN.png immagini, cNN.mp4 clip animate -> short.mp4"""
import json, math, re, subprocess, sys, wave
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)
D = "work/st1"; W, H, FPS, SP = 1080, 1920, 30, 1.04
BOLD = "assets/fonts/BeVietnamPro-Bold.ttf"; BLK = "assets/fonts/Montserrat-Black.ttf"
words = [[w, a / SP, b / SP] for w, a, b in json.load(open(f"{D}/words0.json"))]
END = words[-1][2] + .7; NF = int(END * FPS)
# (inizio voce originale, sorgente, zoom inizio, zoom fine, centro x, centro y)
SH = [(0, "c01", 1.0, 1.22, .5, .3), (4.62, "i02", 1.12, 1.5, .38, .42), (7.1, "c03", 1.0, 1.15, .5, .6), (10.0, "c04", 1.0, 1.15, .5, .5),
      (13.9, "c05+0.9", 1.0, 1.12, .6, .5), (18.95, "c06", 1.0, 1.08, .5, .4), (21.28, "c01+3.6", 1.05, 1.2, .5, .3), (23.5, "c06+0.9", 1.0, 1.05, .5, .4), (25.35, "c07", 1.0, 1.12, .2, .5),
      (28.3, "c08", 1.05, 1.35, .5, .45), (31.0, "c09", 1.0, 1.12, .5, .5), (33.05, "c10", 1.0, 1.2, .6, .5), (35.95, "c11", 1.0, 1.15, .5, .5),
      (39.5, "c12", 1.0, 1.12, .5, .6), (41.5, "c12+1.2", 1.5, 1.9, .95, .2), (44.02, "c12~", 1.3, 1.36, .6, .55)]
SH = [(a / SP, *r) for a, *r in SH]; A_AT, B_AT, CTA = 44.02 / SP, 45.94 / SP, 47.5 / SP

def reader(name):
    c = cv2.VideoCapture(f"{D}/{name}.mp4"); fps = c.get(5) or 24; fr = []
    while True:
        ok, f = c.read()
        if not ok: break
        fr.append(f)
    assert fr, name; return fr, fps
cache = {}
def src(name):
    k = name[:3]
    if k not in cache:
        if len(cache) > 3: cache.pop(next(iter(cache)))
        if k[0] == "i":
            im = cv2.imread(f"{D}/{k}.png"); cache[k] = ([im], 1)
        else: cache[k] = reader(k)
    return cache[k]
# c12: solo i primi 2,5 s sono buoni
def frame(i, t):
    a, n, z0, z1, fx, fy = SH[i]; b = SH[i + 1][0] if i + 1 < len(SH) else END; u = t - a; p = u / (b - a)
    fr, fps = src(n); off = float(n[4:]) if "+" in n else 0; q = (off + u * {"c12": .6, "c09": .6}.get(n[:3], 1)) * fps
    if "~" in n: L = int(2.4 * fps); q = q % (2 * L); q = L * 2 - q if q > L else q  # avanti e indietro
    im = fr[int(min(q, len(fr) - 1))]; h, w = im.shape[:2]; z = max(W / w, H / h) * (z0 + (z1 - z0) * p)
    if i and u < .12: z *= 1 + .12 * (1 - u / .12)
    sx = sy = 0
    if n == "c09": sx, sy = 14 * math.sin(t * 61), 12 * math.sin(t * 47 + 1)
    if i >= 13: sy = 3 * math.sin(t * 9)
    M = np.float32([[z, 0, (W - w * z) * fx + sx], [0, z, (H - h * z) * fy + sy]])
    return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

F = {}
def fnt(p, s): return F.setdefault((p, s), ImageFont.truetype(p, s))
def paste(f, im, x, y, al=1.0):
    h, w = im.shape[:2]; x, y = int(x), int(y); X0, Y0, X1, Y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
    if X1 <= X0 or Y1 <= Y0: return
    s = im[Y0 - y:Y1 - y, X0 - x:X1 - x].astype(np.float32); a = s[:, :, 3:] / 255 * al
    f[Y0:Y1, X0:X1] = (f[Y0:Y1, X0:X1] * (1 - a) + s[:, :, :3] * a).astype(np.uint8)
def bgra(im): return np.array(im)[:, :, [2, 1, 0, 3]]
memo = {}
def txt(t, p, s, col):
    k = (t, p, s, col)
    if k not in memo:
        f = fnt(p, s); w = int(f.getlength(t)) + 40; im = Image.new("RGBA", (w, int(s * 1.5) + 20)); d = ImageDraw.Draw(im)
        d.text((20, 14), t, font=f, fill=(0, 0, 0, 190), stroke_width=9, stroke_fill=(0, 0, 0, 150)); im = Image.fromarray(cv2.GaussianBlur(np.array(im), (0, 0), 4))
        d = ImageDraw.Draw(im); d.text((20, 10), t, font=f, fill=col + (255,), stroke_width=3, stroke_fill=(0, 0, 0, 255)); memo[k] = bgra(im)
    return memo[k]

# testo mostrato (stesso numero di parole sentite, con i numeri sistemati)
FIX = {"nightguard": "night guard,", "6": "six", "40": "forty", "4": "four"}
disp = []
for w, a, b in words:
    if w.startswith(".33") and disp: disp[-1][0] = "3:33" + ("," if "," in w else "."); disp[-1][2] = b; continue
    disp.append([FIX.get(w, w), a, b])
red = re.compile(r"^(blood|never|3:33|stops|your|shoes|behind|not|face)\W*$", re.I)
G, cur = [], []
for w in disp:
    if cur and (w[1] - cur[-1][2] > .45 or len(" ".join(x[0] for x in cur)) + len(w[0]) > 21): G.append(cur); cur = []
    cur.append(w)
    if re.search(r"[.!?]$", w[0]): G.append(cur); cur = []
if cur: G.append(cur)
def subs(f, t):
    if t >= A_AT - .05 and t < CTA - .05: return
    g = next((g for i, g in enumerate(G) if g[0][1] - .05 <= t < (G[i + 1][0][1] - .05 if i + 1 < len(G) else 99)), None)
    if not g or t > g[-1][2] + .9: return
    s = 84; f0 = fnt(BOLD, s); ws = [f0.getlength(w[0]) for w in g]; sp = 24; x = (W - sum(ws) - sp * (len(ws) - 1)) / 2
    for (w, a, b), l in zip(g, ws):
        if t >= a - .05:
            on = t < b + .06; hot = red.match(w); col = (255, 74, 60) if hot else (255, 255, 255) if on else (196, 200, 200)
            paste(f, txt(w, BOLD, s, col), x - 20, 285 - (6 if on else 0) * math.exp(-(t - a) * 8))
        else: paste(f, txt(w, BOLD, s, (196, 200, 200)), x - 20, 285, .22)
        x += l + sp

def card(letter, l1, l2, thumb, col):
    im = Image.new("RGBA", (980, 230)); d = ImageDraw.Draw(im); d.rounded_rectangle((3, 3, 976, 226), 26, fill=(8, 12, 14, 235), outline=col + (255,), width=6)
    th = Image.fromarray(cv2.cvtColor(thumb, cv2.COLOR_BGR2RGB)).resize((220, 218)); m = Image.new("L", (220, 218), 0); ImageDraw.Draw(m).rounded_rectangle((-40, 0, 219, 217), 22, fill=255); im.paste(th, (750, 6), m)
    d.text((38, 30), letter, font=fnt(BLK, 135), fill=col); d.text((205, 45), l1, font=fnt(BOLD, 60), fill=(255, 255, 255)); d.text((205, 120), l2, font=fnt(BOLD, 60), fill=(255, 255, 255))
    return bgra(im)
i10, i12 = cv2.imread(f"{D}/i10.png"), cv2.imread(f"{D}/i12.png"); h, w = i10.shape[:2]
crop = lambda im, x0, y0, x1: im[int(y0 * h):int(y0 * h) + int((x1 - x0) * w), int(x0 * w):int(x1 * w)]
CA = card("A", "You look at", "the passenger", crop(i10, .47, .36, .83), (255, 176, 46)); CB = card("B", "You turn", "around", cv2.convertScaleAbs(crop(i12, .74, .17, 1.0), alpha=1.5), (70, 214, 200))
def panel(f, t):
    if t < A_AT: return
    f[:] = (f * (1 - .45 * min(1, (t - A_AT) / .25))).astype(np.uint8)
    for im, at, y in ((CA, A_AT, 1010), (CB, B_AT, 1265)):
        if t > at:
            p = 1 - (1 - min(1, (t - at) / .22)) ** 3; pul = 0
            if t > CTA: pul = 6 * math.sin((t - CTA) * 7 + (0 if y == 1010 else math.pi))
            paste(f, im, 50 - (1 - p) * 1000, y + pul)
    if t < CTA - .05:
        paste(f, (q := txt("What do you do?", BOLD, 92, (255, 255, 255))), (W - q.shape[1]) / 2, 300)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); vig = np.clip(1.08 - .55 * (((xx / W - .5) * 1.25) ** 2 + ((yy / H - .52) * 1.15) ** 2) * 2, .35, 1); vig = cv2.merge([(vig * 255).astype(np.uint8)] * 3)
rg = np.random.default_rng(3); grain = [cv2.resize(rg.normal(0, 3.5, (H // 2, W // 2)).astype(np.float32), (W, H)) for _ in range(6)]
def render(n):
    t = n / FPS; i = max(k for k, s in enumerate(SH) if t >= s[0] - 1e-6); f = frame(i, t); f = cv2.multiply(f, vig, scale=1 / 255)
    f = np.clip(f.astype(np.float32) + grain[(n // 2) % 6][:, :, None], 0, 255).astype(np.uint8)
    if t < 2.35:
        al = min(1, (2.35 - t) / .3)
        for s, z, y, c in (("PART 1", 150, 1330, (255, 74, 60)), ("THE STATION", 96, 1500, (255, 255, 255))): q = txt(s, BLK, z, c); paste(f, q, (W - q.shape[1]) / 2, y, al)
    panel(f, t); subs(f, t); return f
if "--frames" in sys.argv:
    ts = [SH[i][0] + .55 * ((SH[i + 1][0] if i + 1 < len(SH) else END) - SH[i][0]) for i in range(len(SH))] + [.3, END - .5]
    fs = [cv2.resize(render(int(t * FPS)), (300, 534)) for t in ts]; cv2.imwrite(f"{D}/frames.jpg", np.vstack([np.hstack(fs[k:k + 6]) for k in range(0, 18, 6)])); sys.exit()

# ---------- audio sintetizzato ----------
SR = 44100; N = int(SR * END); tt = np.arange(N) / SR; A = np.zeros(N, np.float32); r = np.random.default_rng(5)
def add(at, x, v): p = max(0, int(at * SR)); e = min(N, p + len(x)); A[p:e] += v * x[:e - p].astype(np.float32)
def noise(d, lo, hi):
    n = int(d * SR); X = np.fft.rfft(r.standard_normal(n)); fq = np.fft.rfftfreq(n, 1 / SR); X[(fq < lo) | (fq > hi)] = 0; y = np.fft.irfft(X, n); return y / abs(y).max()
def env(d, a, q): t = np.arange(int(d * SR)) / SR; return np.minimum(1, t / a) * np.exp(-np.maximum(0, t - a) * q)
boom = lambda d=1.6: np.sin(2 * np.pi * (36 * np.arange(int(d * SR)) / SR + 9 * (1 - np.exp(-np.arange(int(d * SR)) / SR * 9)))) * env(d, .005, 3)
tick = noise(.05, 1800, 5200) * env(.05, .001, 110)
stop, train = SH[9][0], SH[10][0]
dr = sum(np.sin(2 * np.pi * f * tt + 2.2 * np.sin(2 * np.pi * .07 * k * tt)) * v for k, (f, v) in enumerate(((55, 1), (58.3, .6), (82.4, .45), (116.5, .22), (164.8, .1)), 1))
dr = dr / 2.4 * (.55 + .45 * tt / END) * np.where((tt > stop + 1.0) & (tt < train), .15, 1); dr = np.convolve(dr, np.ones(441) / 441, "same") * 2; A += (.16 * dr).astype(np.float32)
A += (.035 * noise(END, 200, 900) * (.6 + .4 * np.sin(2 * np.pi * .13 * tt))).astype(np.float32)
for k in np.arange(4.6, stop + 1.2, 1.0): add(k, tick, .16); add(k + .5, tick, .09)
for k in (0, 2, 3, 4, 5, 7, 9, 12, 14): add(SH[k][0], boom(), .45 if k in (0, 7, 9, 12) else .26)
for k in range(1, len(SH)): add(SH[k][0] - .22, noise(.4, 300, 2600) * np.sin(np.linspace(0, np.pi, int(.4 * SR))) ** 2, .12)
L = SH[11][0] + .6 - train; q = noise(L + .5, 30, 380) * np.minimum(1, np.arange(int((L + .5) * SR)) / SR / 1.6) ** 1.5; q[-int(.5 * SR):] *= np.linspace(1, 0, int(.5 * SR)); add(train - .3, q, .75)
T = np.arange(int(2.0 * SR)) / SR; add(train + .15, sum(np.sin(2 * np.pi * f * T) for f in (277, 349, 415, 440)) / 4 * np.minimum(1, T / .15) * np.minimum(1, (2.0 - T) / .6), .20)
add(SH[11][0], noise(1.8, 2500, 9000) * env(1.8, .08, 2), .16)
k = SH[12][0]; gap = .95
while k < END - .4: add(k, boom(.35), .5); add(k + .22, boom(.3), .34); k += gap; gap = max(.55, gap - .035)
hs = sum(np.sin(2 * np.pi * f * np.arange(int(4.6 * SR)) / SR * (1 + .012 * np.arange(int(4.6 * SR)) / SR)) for f in (932, 987, 1046)) / 3; add(SH[13][0], hs * np.linspace(0, 1, len(hs)) ** 2, .09)
add(A_AT, boom(), .5); add(B_AT, boom(), .5)
with wave.open(f"{D}/fx.wav", "wb") as w_: w_.setnchannels(1); w_.setsampwidth(2); w_.setframerate(SR); w_.writeframes((np.clip(A, -1, 1) * 32000).astype(np.int16).tobytes())
w0, w1 = 41.45 / SP, 44.0 / SP  # il sussurro: voce filtrata con eco
fc = (f"[1:a]atempo={SP},aresample=44100,highpass=f=60,acompressor=threshold=-20dB:ratio=2.5:attack=5:release=90,asplit[a][b];[a]volume=0:enable='between(t,{w0:.2f},{w1:.2f})'[n];"
      f"[b]volume=0:enable='not(between(t,{w0:.2f},{w1:.2f}))',highpass=f=420,aecho=0.8:0.7:45|90:0.45|0.3,volume=1.6[s];[n][s]amix=2:normalize=0,aformat=channel_layouts=stereo,apad=pad_dur=2,asplit[v][k];"
      f"[2:a]aformat=channel_layouts=stereo[fx];[fx][k]sidechaincompress=threshold=0.05:ratio=3:attack=15:release=250[fd];[v][fd]amix=2:normalize=0:duration=first,loudnorm=I=-15:TP=-1.5,aresample=44100[o]")
parts = 4; step = math.ceil(NF / parts)
if "--part" in sys.argv:
    p = int(sys.argv[-1]); e = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-threads", "1", "-pix_fmt", "yuv420p", f"{D}/part{p}.mp4"], stdin=subprocess.PIPE)
    for n in range(p * step, min(NF, (p + 1) * step)): e.stdin.write(render(n).tobytes())
    e.stdin.close(); sys.exit(e.wait())
ps = [subprocess.Popen([sys.executable, __file__, "--part", str(p)]) for p in range(parts)]; assert not any(p.wait() for p in ps)
open(f"{D}/l.txt", "w").write("".join(f"file part{p}.mp4\n" for p in range(parts)))
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-i", f"{D}/l.txt", "-i", f"{D}/voice.mp3", "-i", f"{D}/fx.wav", "-filter_complex", fc, "-map", "0:v", "-map", "[o]", "-t", f"{NF / FPS:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{D}/short.mp4"], check=True)
print("ok", round(END, 1), "s")
