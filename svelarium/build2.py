"""Svelarium, motore grafico 2 (dal 26/12/2026): fotogrammi disegnati in Python (OpenCV + PIL) e passati a ffmpeg.
Sottotitoli parola per parola, titoli animati, contatori, confronti di scala, transizioni con effetti sonori, clip animate.

Uso: .venv/bin/python build2.py ID [--check]   (legge month.py; voce work/m/ID/voice.mp3; esce work/m/ID/short.mp4)

Un video in month.py = dict(id, shots=[S(...)], song, ...). S(testo, img, head=(riga1, riga2), ...):
  testo  parlato; {duemila|2.000} = si dice "duemila", si legge "2.000"
  img    id in work/lib (foto), "c:nome" clip work/clips/nome.mp4, "a:nome" immagine IA work/ai/nome.png; lista = tagli veloci
  fx,fy  punto da inquadrare (0-1); z=(inizio,fine) zoom; fit=frazione della larghezza (globi interi su nero)
  count  (da, a, formato) numero che scorre nella riga 1;  cmp=[(img, diametro_px, etichetta, x, y)] confronto di scala
"""
import json, os, re, subprocess, sys, difflib, unicodedata, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
cv2.setNumThreads(1)
D = os.path.dirname(os.path.abspath(__file__)); W, H, FPS = 1080, 1920, 30
FONT = f"{D}/assets/fonts/Montserrat-Black.ttf"
YEL, WHT, RED, DARK, CYA = (255, 208, 40), (255, 255, 255), (235, 40, 45), (12, 12, 20), (120, 225, 255)
ns = {}; exec(open(f"{D}/month.py").read(), ns)
VID = sys.argv[1]; V = next(v for v in ns["VIDEOS"] if v["id"] == VID); OUT = f"{D}/work/m/{VID}"
VOICE = f"{OUT}/voice_f.mp3"

# ---------- testo parlato -> parole con tempi ----------
norm = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
toks = []  # [shot, mostrato, parole normalizzate]
for si, s in enumerate(V["shots"]):
    for m in re.finditer(r"\{([^|]+)\|([^}]+)\}(\S*)|(\S+)", s["text"]):
        said, shown = (m[1], m[2] + (m[3] or "")) if m[1] else (m[4], m[4])
        toks.append([si, shown, [norm(x) for x in said.split() if norm(x)] or [""]])
words = json.load(open(f"{OUT}/words.json")); wn = [norm(w[0]) for w in words]
flat = [(ti, n) for ti, t in enumerate(toks) for n in t[2]]
st, en = [None] * len(toks), [None] * len(toks)
def setw(ti, a, b):
    st[ti] = a if st[ti] is None else min(st[ti], a); en[ti] = b if en[ti] is None else max(en[ti], b)
matched = 0
for op, a0, a1, b0, b1 in difflib.SequenceMatcher(None, [f[1] for f in flat], wn, autojunk=False).get_opcodes():
    if op == "equal":
        for k in range(a1 - a0): setw(flat[a0 + k][0], words[b0 + k][1], words[b0 + k][2]); matched += 1
    elif op == "replace":  # stessa zona, parole trascritte diversamente (numeri in cifre, storpiature): tempo diviso per lunghezza
        t0, t1 = words[b0][1], words[b1 - 1][2]; L = [max(1, len(flat[k][1])) for k in range(a0, a1)]; x = t0
        for k in range(a0, a1):
            y = x + (t1 - t0) * L[k - a0] / sum(L); setw(flat[k][0], x, y); x = y
for i in range(len(toks)):
    if st[i] is None:
        p = en[i - 1] if i else 0.0; q = next((st[j] for j in range(i + 1, len(toks)) if st[j] is not None), words[-1][2])
        st[i], en[i] = p, max(p + .05, min(q, p + .3))
for i in range(1, len(toks)): st[i] = max(st[i], st[i - 1] + .02)
ratio = matched / len(flat)
if ratio < .75: print(f"ATTENZIONE {VID}: allineamento {ratio:.2f}")
TOTAL = words[-1][2] + 0.35; NF = int(TOTAL * FPS)
bounds = [0.0] + [max(0.05, st[next(i for i, t in enumerate(toks) if t[0] == k)] - .08) for k in range(1, len(V["shots"]))] + [TOTAL]

# ---------- immagini ----------
def path(i):
    return f"{D}/work/clips/{i[2:]}.mp4" if i[:2] == "c:" else f"{D}/work/ai/{i[2:]}.png" if i[:2] == "a:" else f"{D}/work/lib/{i}.jpg"
cache = {}
def load(i):
    if i not in cache:
        im = cv2.imread(path(i)); assert im is not None, path(i); cache[i] = im
    return cache[i]
def grade(im, sat=1.12, con=1.06):
    g = cv2.cvtColor(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR)
    return cv2.addWeighted(cv2.addWeighted(im, sat, g, 1 - sat, 0), con, im, 0, -4)
def disc(i):  # ritaglia il globo dal nero
    im = load(i); m = im.max(2) > 22; ys = np.where(m.mean(1) > .02)[0]; xs = np.where(m.mean(0) > .02)[0]
    return im[ys[0]:ys[-1] + 1, xs[0]:xs[-1] + 1]
class Still:
    def __init__(s, i, fit=None, crop=None):
        im = load(i)
        if crop: h, w = im.shape[:2]; im = im[int(crop[1] * h):int(crop[3] * h), int(crop[0] * w):int(crop[2] * w)]
        h, w = im.shape[:2]; base = max(W / w, H / h) if not fit else fit * W / w
        k = base * 1.25
        s.im = grade(cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)); s.k = 1.25; s.fit = fit; s.bg = None
        if fit and im[[0, -1]].mean() > 14:
            c = max(W / w, H / h); b = cv2.resize(im, (int(w * c) + 2, int(h * c) + 2)); y, x = (b.shape[0] - H) // 2, (b.shape[1] - W) // 2
            s.bg = cv2.GaussianBlur(b[y:y + H, x:x + W], (0, 0), 40) // 2
    def frame(s, z, fx, fy, dx=0, dy=0, t=0):
        h, w = s.im.shape[:2]; q = z / s.k; vw, vh = w * q, h * q
        ox = (W - vw) * (.5 if s.fit else fx) + dx; oy = ((H - vh) * (fy if s.fit else fy)) + dy
        M = np.float32([[q, 0, ox], [0, q, oy]])
        if s.bg is not None:
            return cv2.warpAffine(s.im, M, (W, H), dst=s.bg.copy(), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_TRANSPARENT)
        return cv2.warpAffine(s.im, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT if s.fit else cv2.BORDER_REPLICATE)
class Clip:
    def __init__(s, i, dur):
        c = cv2.VideoCapture(path(i)); s.f = []; fps = c.get(5) or 24
        while True:
            ok, f = c.read()
            if not ok: break
            s.f.append(f)
        assert s.f, path(i); s.rate = fps * min(1.0, max(.55, len(s.f) / fps / max(dur, .1))); s.fit = None
    def frame(s, z, fx, fy, dx=0, dy=0, t=0):
        a = min(t * s.rate, len(s.f) - 1.001); im = s.f[int(a)]; h, w = im.shape[:2]; q = max(W / w, H / h) * z
        M = np.float32([[q, 0, (W - w * q) * fx + dx], [0, q, (H - h * q) * fy + dy]])
        return cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
class Cmp:
    fit = None
    def __init__(s, items, t0=0):
        s.it = []; s.t0 = t0  # t0: nel primo fotogramma il globo grande c'e' gia'
        for i, dia, lab, x, y in items:
            if i == "ring": s.it.append((None, text_img(lab, 40, WHT), dia, (x, y))); continue
            d = disc(i); d = grade(cv2.resize(d, (int(dia), int(dia * d.shape[0] / d.shape[1])), interpolation=cv2.INTER_AREA))
            s.it.append((d, text_img(lab, 52, WHT) if lab else None, x, y))
        r = np.random.default_rng(3); s.bg = np.zeros((H, W, 3), np.uint8)
        for _ in range(260): cv2.circle(s.bg, (int(r.integers(W)), int(r.integers(H))), 1, [int(r.integers(60, 190))] * 3, -1)
    def frame(s, z, fx, fy, dx=0, dy=0, t=0):
        f = s.bg.copy()
        for n, (d, lab, x, y) in enumerate(s.it):
            p = ease_back(min(1, max(0, (t + s.t0 - .12 - .35 * n) / .4)))
            if p <= .02: continue
            if d is None:  # orbita: (None, etichetta, diametro, centro)
                c, R = (int(y[0]), int(y[1])), int(x / 2 * p * (1 + .015 * t)); cv2.circle(f, c, R + 1, (0, 0, 0), 9, cv2.LINE_AA); cv2.circle(f, c, R, (255, 255, 255), 4, cv2.LINE_AA)
                if p > .9: paste(f, lab, c[0], c[1] + R)
                continue
            q = p * (1 + .015 * t); e = cv2.resize(d, None, fx=q, fy=q, interpolation=cv2.INTER_LINEAR); h, w = e.shape[:2]
            x0, y0 = int(x - w / 2), int(y - h / 2); X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
            if X1 > X0 and Y1 > Y0: f[Y0:Y1, X0:X1] = np.maximum(f[Y0:Y1, X0:X1], e[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0])
            if lab is not None and p > .9: paste(f, lab, min(W - 180, max(180, x)), min(1180, y + h / 2 + 50))
        return f

# ---------- testi ----------
def fnt(z): return ImageFont.truetype(FONT, z)
def text_img(t, size, col, box=None, maxw=W - 90, stroke=None):
    f = fnt(size)
    while f.getlength(t) > maxw - (60 if box else 0): size -= 3; f = fnt(size)
    st_ = 0 if box else (stroke or max(6, size // 11)); px = 30 if box else st_ + 14; py = 16 if box else st_ + 14
    l, tp, r, b = f.getbbox(t, stroke_width=st_); asc = f.getbbox("ÀH", stroke_width=st_)
    w, h = int(f.getlength(t)) + 2 * px, (asc[3] - asc[1]) + 2 * py - (int(size * .12) if box else 0)
    im = Image.new("RGBA", (w, h + 8), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    y = py - asc[1] - (int(size * .09) if box else 0)
    if box: d.rounded_rectangle((0, 0, w - 1, h - 1), 22, fill=box + (255,))
    else:
        d.text((px, y + 7), t, font=f, fill=(0, 0, 0, 150), stroke_width=st_, stroke_fill=(0, 0, 0, 150))
    d.text((px, y), t, font=f, fill=col + (255,), stroke_width=st_, stroke_fill=(0, 0, 0, 255))
    a = np.array(im); return a[:, :, [2, 1, 0, 3]]
def paste(f, im, cx, cy, sc=1.0, al=1.0):
    if sc != 1.0: im = cv2.resize(im, None, fx=max(sc, .02), fy=max(sc, .02), interpolation=cv2.INTER_LINEAR)
    h, w = im.shape[:2]; x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if X1 <= X0 or Y1 <= Y0: return
    s = im[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; a = (s[:, :, 3:].astype(np.uint16) * int(256 * al)) >> 8; r = f[Y0:Y1, X0:X1]
    r[:] = ((r.astype(np.uint16) * (255 - a) + s[:, :, :3].astype(np.uint16) * a) // 255).astype(np.uint8)
def ease_back(x): c = 1.9; x -= 1; return 1 + (c + 1) * x ** 3 + c * x * x
def ease_out(x): return 1 - (1 - min(1, max(0, x))) ** 3
memo = {}
def T(*a, **k):
    key = (a, tuple(k.items()))
    if key not in memo: memo[key] = text_img(*a, **k)
    return memo[key]
def fmt(v, f):
    if f == "#x": return f"{v:.0f}"  # anni: senza punto
    n = f"{v:,.0f}".replace(",", "."); return f.replace("#", n)

# ---------- sottotitoli: gruppi di 1-3 parole ----------
groups, cur = [], []
def flush():
    global cur
    if cur: groups.append(cur); cur = []
for i, t in enumerate(toks):
    if cur and (t[0] != toks[cur[-1]][0] or sum(len(toks[j][1]) + 1 for j in cur) + len(t[1]) > 15 or len(cur) == 3): flush()
    cur.append(i)
    if re.search(r"[.,:;?!…]$", t[1]): flush()
flush()
clean = lambda w: re.sub(r"[.,:;…]+$", "", w).upper()
def group_layout(g, hot):
    size = 104; ws = [clean(toks[i][1]) for i in g]; sp = 30
    while sum(fnt(size).getlength(w) for w in ws) + sp * (len(ws) - 1) > W - 130: size -= 4
    xs = [fnt(size).getlength(w) for w in ws]; x = (W - sum(xs) - sp * (len(ws) - 1)) / 2; o = []
    for w, l, i in zip(ws, xs, g): o.append((T(w, size, YEL if i == hot else WHT, maxw=9999), x + l / 2)); x += l + sp
    return o

# ---------- scaletta segmenti ----------
segs = []
for k, s in enumerate(V["shots"]):
    a, b = bounds[k], bounds[k + 1]; imgs = s["img"] if isinstance(s["img"], list) else [s["img"]]; n = len(imgs)
    for j, im in enumerate(imgs):
        a1, b1 = a + (b - a) * j / n, a + (b - a) * (j + 1) / n
        if j == n - 1: b1 = b
        o = {**s, **(s.get("per", {}).get(j, {}))}
        src = Cmp(o["cmp"], .5 if not segs else 0) if o.get("cmp") else Clip(im, b1 - a1) if im[:2] == "c:" else Still(im, o.get("fit"), o.get("crop"))
        segs.append(dict(a=a1, b=b1, k=k, j=j, src=src, fx=o.get("fx", .5), fy=o.get("fy", .5),
                         z=o.get("z") or ((1.02, 1.10) if im[:2] == "c:" else (1.0, 1.22) if len(segs) % 2 == 0 else (1.25, 1.04))))
if "--check" in sys.argv: print(VID, round(TOTAL, 1), f"{ratio:.2f}", [round(b, 1) for b in bounds]); sys.exit()

yy = np.linspace(0, 1, H)[:, None]; xx = np.linspace(-1, 1, W)[None]
mask = 1 - .62 * np.clip(1 - yy / .36, 0, 1) ** 1.2 - .5 * np.clip((yy - .55) / .45, 0, 1) ** 1.3 * (1 - .15 * 0) - .16 * xx ** 2
mask = cv2.merge([(np.clip(mask, .12, 1) * 255).astype(np.uint8)] * 3)
R = np.random.default_rng(7); dust = [(R.uniform(0, W), R.uniform(0, H), R.uniform(8, 40), R.uniform(-9, 9), int(R.integers(1, 4)), R.uniform(.25, .8), R.uniform(0, 6)) for _ in range(55)]
sub_at = bounds[max(1, int(len(V["shots"]) * .6))] + .25
SUB = np.array(0)

def render(n):
    t = n / FPS; sg = next((x for x in reversed(segs) if t >= x["a"]), segs[0]); i = segs.index(sg); u = t - sg["a"]; L = max(.1, sg["b"] - sg["a"])
    z0, z1 = sg["z"]; p = u / L; z = z0 + (z1 - z0) * p; fx, fy = sg["fx"], sg["fy"]
    if L > 3.0 and p > .52 and not isinstance(sg["src"], Cmp): z *= 1.17 - .10 * math.exp(-(p - .52) * L * 9)  # punch-in a meta' inquadratura
    dx = dy = 0; kind = (i * 7 + len(VID)) % 3; TR = .2; whip = 0
    if i and u < TR:
        e = 1 - ease_out(u / TR)
        if kind == 0: whip = e; dx = (1 if i % 2 else -1) * 620 * e; z *= 1 + .25 * e
        elif kind == 1: z *= 1 + .55 * e
        else: z *= 1 + .22 * e
    if i == 0: z *= 1 + .35 * (1 - ease_out(u / .45))
    f = sg["src"].frame(z, fx, fy, dx, dy, t=u)
    if whip > .08: k = int(130 * whip) | 1; f = cv2.blur(f, (k, 1))
    f = cv2.multiply(f, mask, scale=1 / 255)
    for x, y, vy, vx, r, a, ph in dust:
        g = int(150 * a * (.6 + .4 * math.sin(t * 2 + ph))); X, Y = int((x + vx * t) % W), int((y - vy * t) % H)
        ro = f[max(0, Y - r):Y + r, max(0, X - r):X + r]; cv2.add(ro, (g, g, g, 0), dst=ro)
    if i and kind == 2 and u < .16: f = cv2.addWeighted(f, 1, np.full_like(f, 255), .6 * (1 - u / .16), 0)
    # titolo
    k = sg["k"]; s = V["shots"][k]; uh = t - bounds[k]
    if s.get("head"):
        h1, h2 = (tuple(s["head"]) + (None,))[:2]; y = 330
        if s.get("count"):
            a, b, fm = s["count"]; q = ease_out(uh / .9); h1 = fmt(a + (b - a) * q, fm)
            size = 170
            while fnt(size).getlength(fmt(b, fm)) > W - 120: size -= 3
            im = T(h1, size, s.get("col", YEL), maxw=9999)
            if len(memo) > 900: memo.clear()
        else: im = T(h1, 170, s.get("col", WHT))
        sc = ease_back(min(1, .35 + uh / .22 * .65)) if uh < .22 or not k else 1.0
        if k == 0: sc = 1.0 if t > .25 else .8 + .2 * ease_back(t / .25)
        if s.get("count") and .9 < uh < 1.1: sc = 1 + .10 * math.sin((uh - .9) / .2 * math.pi)
        paste(f, im, W / 2, y, sc)
        if h2:
            v = min(1, max(0, (uh - .1) / .2)) if k else 1
            if v > 0: b2 = T(h2, 74, DARK, box=YEL); paste(f, b2, W / 2, y + im.shape[0] / 2 + b2.shape[0] / 2 + 4, .6 + .4 * ease_back(v), v)
    # sottotitoli
    g = next((g for q, g in enumerate(groups) if st[g[0]] - .06 <= t < (st[groups[q + 1][0]] - .06 if q + 1 < len(groups) else TOTAL)), None)
    if g:
        hot = max((i for i in g if st[i] - .04 <= t), default=g[0]); ug = t - (st[g[0]] - .06); sc = .8 + .2 * ease_back(min(1, max(0, ug / .13)))
        for (im, x), ti in zip(group_layout(g, hot), g):
            w = 1 + (.07 * math.exp(-(t - st[ti]) * 9) if ti == hot and t > st[ti] else 0); paste(f, im, W / 2 + (x - W / 2) * sc, 1330, sc * w)
    # iscriviti (pillola, senza voce)
    us = t - sub_at
    if 0 < us < 2.6:
        a = ease_back(min(1, us / .25)) if us < 2.3 else 1 - (us - 2.3) / .3
        paste(f, T("ISCRIVITI", 58, WHT, box=RED), W / 2, 1530, max(.05, a) * (1 + .05 * max(0, math.sin((us - .8) * 9)) * (us > .8)), min(1, max(0, a)))
    return f

# ---------- audio: effetti sintetizzati ----------
SR = 44100; fxs = np.zeros(int(SR * (TOTAL + 1.5)), np.float32); G = np.random.default_rng(1)
def add(at, w, v): p = max(0, int(at * SR)); e = min(len(fxs), p + len(w)); fxs[p:e] += v * w[:e - p]
def whoosh(d=.38, lo=300, hi=3800):
    n = int(SR * d); x = G.standard_normal(n); o = np.zeros(n); y1 = y2 = 0.0
    fr = lo + (hi - lo) * np.sin(np.linspace(0, math.pi, n)) ** 2; c = 1 - np.exp(-2 * math.pi * fr / SR)
    for k in range(n): y1 += c[k] * (x[k] - y1); y2 += .02 * (y1 - y2); o[k] = y1 - y2
    return (o * np.sin(np.linspace(0, math.pi, n)) ** 1.5 / (abs(o).max() + 1e-6)).astype(np.float32)
def boom(d=.7):
    t = np.arange(int(SR * d)) / SR; return (np.sin(2 * math.pi * (42 * t + 14 * (1 - np.exp(-t * 14)))) * np.exp(-t * 6)).astype(np.float32)
def tick(): t = np.arange(int(SR * .03)) / SR; return (np.sin(2 * math.pi * 1900 * t) * np.exp(-t * 180)).astype(np.float32)
def ding(): t = np.arange(int(SR * .7)) / SR; return ((np.sin(2 * math.pi * 1318 * t) + .5 * np.sin(2 * math.pi * 1976 * t)) * np.exp(-t * 7) / 1.5).astype(np.float32)
WH, BO, TI, DI = whoosh(), boom(), tick(), ding(); add(0, BO, .5)
for i, sg in enumerate(segs):
    if i: add(sg["a"] - .16, WH, .20 if sg["j"] == 0 else .13)
for k, s in enumerate(V["shots"]):
    if s.get("count"):
        for q in range(14): add(bounds[k] + .9 * (1 - (1 - q / 14) ** .45), TI, .10)
        add(bounds[k] + .9, BO, .42)
    elif s.get("hit"): add(bounds[k], BO, .5)
add(sub_at, DI, .09)
import wave
with wave.open(f"{OUT}/fx.wav", "wb") as wv: wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(SR); wv.writeframes((np.clip(fxs, -1, 1) * 32000).astype(np.int16).tobytes())
song = f"{D}/assets/songs/{V.get('song', 'output005.mp3')}"
if "--frames" in sys.argv:  # solo controllo: fotogrammi scelti in griglia
    fs = [cv2.resize(render(min(NF - 1, int((b + .55 * (c - b)) * FPS))), (270, 480)) for b, c in zip(bounds, bounds[1:])]
    cv2.imwrite(f"{OUT}/frames.jpg", np.hstack(fs)); sys.exit()
ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
    "-i", VOICE, "-stream_loop", "-1", "-i", song, "-i", f"{OUT}/fx.wav", "-filter_complex",
    f"[1:a]aresample=44100,aformat=channel_layouts=stereo,highpass=f=65,acompressor=threshold=-20dB:ratio=2.8:attack=5:release=80,apad=pad_dur=2,asplit[v1][v2];"
    f"[2:a]aresample=44100,volume=0.26,afade=t=in:d=0.2,afade=t=out:st={TOTAL - .4:.2f}:d=0.4[m];[m][v2]sidechaincompress=threshold=0.03:ratio=5:attack=15:release=250[md];"
    f"[3:a]aformat=channel_layouts=stereo[fx];[v1][md][fx]amix=inputs=3:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5,aresample=44100[a]",
    "-map", "0:v", "-map", "[a]", "-t", f"{NF / FPS:.3f}", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-threads", "2", "-pix_fmt", "yuv420p",
    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/short.mp4"], stdin=subprocess.PIPE)
for n in range(NF): ff.stdin.write(render(n).tobytes())
ff.stdin.close(); assert ff.wait() == 0
print(VID, "ok", round(TOTAL, 1), f"allineamento {ratio:.2f}")
