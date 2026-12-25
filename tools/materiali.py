#!/usr/bin/env python3
"""Genera le superfici della sezione "Abbinamenti" e il disegno della scena "Dal disegno alla casa".

Uso:  python3 tools/materiali.py      (serve solo se si vogliono rigenerare: richiede numpy, scipy, Pillow)
Le superfici sono illustrative, non riproducono articoli di un produttore.
"""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from scipy.ndimage import gaussian_filter, label, map_coordinates

IMG = Path(__file__).resolve().parent.parent / 'assets' / 'img'
OUT = IMG / 'materiali'
OUT.mkdir(exist_ok=True)
N = 1536                       # definizione piena; una copia da 720 serve per la prima apparizione
K = N / 720                    # tutte le misure qui sotto sono pensate su 720 pixel
(OUT / 'hd').mkdir(exist_ok=True)
rng = np.random.default_rng(7)

def noise(scale, seed, ax=None):
    r = np.random.default_rng(seed).standard_normal((N, N))
    sy, sx = ax or (scale, scale); fy, fx = np.fft.fftfreq(N)[:, None], np.fft.rfftfreq(N)[None]      # sfumatura nel dominio delle frequenze: rapida e senza giunte
    g = np.fft.irfft2(np.fft.rfft2(r) * np.exp(-2 * np.pi ** 2 * K ** 2 * ((sy * fy) ** 2 + (sx * fx) ** 2)), (N, N))
    return (g - g.mean()) / g.std()

def fbm(scale, seed, octaves=6):
    return sum(noise(scale / 2 ** k, seed + k) * .55 ** k for k in range(octaves)) / 1.9

def warp(a, dx, dy):
    y, x = np.mgrid[0:N, 0:N].astype(float)
    return map_coordinates(a, [y + dy * K, x + dx * K], order=1, mode='wrap')

def ramp(t, stops):
    t = np.clip(t, 0, 1); xs = [s[0] for s in stops]; cs = np.array([s[1] for s in stops], float)
    return np.stack([np.interp(t, xs, cs[:, c]) for c in range(3)], -1)

def save(name, a, q=80):
    a = a + np.random.default_rng(99).standard_normal((N, N, 1)) * 1.6      # grana finissima: toglie l'aspetto di plastica
    im = Image.fromarray(np.clip(a, 0, 255).astype('uint8')); im.save(OUT / 'hd' / f'{name}.webp', quality=max(q, 84), method=4); im.resize((720, 720), Image.LANCZOS).save(OUT / f'{name}.webp', quality=q, method=6)

def veins(scale, seed, width, amount=60):
    f = warp(fbm(scale, seed, 6), fbm(70, seed + 20) * amount, fbm(70, seed + 40) * amount)
    return np.exp(-(np.abs(f) / width) ** 1.1)

# marmo blu con vene chiare e un filo d'oro
base = ramp(.5 + fbm(60, 11) * .24, [(0, (9, 20, 52)), (.5, (20, 50, 118)), (1, (50, 94, 172))])
v = veins(80, 31, .035) * np.clip(.55 + fbm(50, 71) * .5, 0, 1) + veins(38, 51, .03) * .35 * np.clip(.3 + fbm(40, 72) * .7, 0, 1)
a = base + np.clip(v, 0, 1)[..., None] * (np.array([206, 218, 238]) - base) * .72
v = veins(95, 61, .016, 85) * np.clip(.35 + fbm(55, 73) * .9, 0, 1)
save('marmo-blu', a + np.clip(v * 1.25, 0, 1)[..., None] * (np.array([222, 176, 98]) - a) * .92 + noise(.7, 5)[..., None] * 2)

# nero Marquinia
base = ramp(.5 + fbm(50, 111) * .22, [(0, (14, 14, 16)), (1, (44, 43, 46))])
v = veins(100, 137, .02, 80) * np.clip(.75 + fbm(60, 171) * .6, 0, 1) + veins(45, 151, .012) * .5 * np.clip(.4 + fbm(40, 172) * .8, 0, 1)
save('marquinia', base + np.clip(v, 0, 1)[..., None] * (np.array([232, 228, 222]) - base) * .92)

# travertino
band = noise(1, 201, (7, 120)) * .5 + noise(1, 202, (2.2, 60)) * .35 + fbm(80, 203) * .3
a = ramp(.5 + band * .25, [(0, (188, 166, 136)), (.5, (212, 194, 166)), (1, (232, 219, 197))])
pits = np.clip((noise(1, 204, (1.4, 5)) * .7 + noise(1, 205, (5, 40)) * .8 - 1.75) * 1.6, 0, 1)
save('travertino', a - pits[..., None] * np.array([62, 60, 54]))

# intonaco chiaro e cemento
save('intonaco', ramp(.5 + fbm(90, 301) * .22 + noise(1.2, 306) * .05, [(0, (206, 197, 181)), (1, (238, 231, 219))]))
save('cemento', ramp(.5 + fbm(90, 311) * .26 + noise(1.0, 316) * .06, [(0, (116, 114, 111)), (1, (172, 169, 164))]))

# rovere a listoni
a = np.zeros((N, N, 3)); rows = 8; h = N // rows
for r in range(rows):
    off = int(rng.integers(0, N)); L = int(rng.integers(300, 460) * K); s = 400 + r * 9
    grain = noise(1, s, (1.1, 90)) * .45 + noise(1, s + 1, (4, 150)) * .55
    knots = warp(grain, noise(40, s + 2) * 4, noise(1, s + 3, (14, 90)) * 9)
    for y0 in [r * h]:
        seg = knots[y0:y0 + h].copy()
        tone = np.zeros(N)
        for k in range(-2, 4):
            lo, hi = off + k * L, off + (k + 1) * L
            tone[max(0, lo):max(0, min(N, hi))] = rng.uniform(-.16, .16)
        col = ramp(.5 + seg * .17 + tone, [(0, (128, 92, 58)), (.5, (176, 135, 92)), (1, (208, 171, 125))])
        for k in range(-2, 4):
            x = off + k * L
            if 0 <= x < N: col[:, max(0, x - 2):x + 1] *= .55
        col[-3:] *= .58; col[:2] *= .85
        a[y0:y0 + h] = col
save('rovere', a, 82)

# cotto: piastrelle con toni diversi
a = np.zeros((N, N, 3)); t = N // 6
f = fbm(30, 501) * .16 + noise(1.3, 507) * .06
for i in range(6):
    for j in range(6):
        s = np.s_[i * t:(i + 1) * t, j * t:(j + 1) * t]
        a[s] = ramp(.5 + f[s] + rng.uniform(-.2, .2), [(0, (140, 74, 48)), (.5, (178, 103, 69)), (1, (208, 141, 101))])
save('cotto', a)

# maiolica: disegno originale a quarto di giro (blu cobalto, ocra, azzurro su bianco stannifero)
S = 960
def tile():
    im = Image.new('RGB', (S, S), (240, 232, 214)); d = ImageDraw.Draw(im)
    B, O, G = (30, 62, 122), (205, 142, 46), (92, 134, 190); c = S / 2
    def rot(pts, k): 
        a = np.pi / 2 * k; return [(c + (x - c) * np.cos(a) - (y - c) * np.sin(a), c + (x - c) * np.sin(a) + (y - c) * np.cos(a)) for x, y in pts]
    def petal(ang, r0, r1, w, col):
        u = np.linspace(0, 1, 40); r = r0 + (r1 - r0) * u; ww = w * np.sin(np.pi * u ** .8)
        p = [(c + rr * np.cos(ang) - s * np.sin(ang), c + rr * np.sin(ang) + s * np.cos(ang)) for rr, s in zip(r, ww)] + [(c + rr * np.cos(ang) + s * np.sin(ang), c + rr * np.sin(ang) - s * np.cos(ang)) for rr, s in zip(r[::-1], ww[::-1])]
        d.polygon(p, fill=col)
    for k in range(4):      # angoli: quarti di cerchio che si completano tra piastrelle vicine
        x, y = [(0, 0), (S, 0), (S, S), (0, S)][k]
        for r, col in [(330, B), (296, (240, 232, 214)), (262, O), (214, (240, 232, 214)), (150, B), (84, O)]:
            d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    for k in range(4):
        petal(np.pi / 2 * k, 90, 470, 92, B); petal(np.pi / 2 * k, 170, 400, 40, (240, 232, 214)); petal(np.pi / 2 * k, 210, 370, 18, O)
        petal(np.pi / 4 + np.pi / 2 * k, 90, 330, 66, G); petal(np.pi / 4 + np.pi / 2 * k, 150, 285, 22, (240, 232, 214))
    d.ellipse([c - 104, c - 104, c + 104, c + 104], fill=(240, 232, 214)); d.ellipse([c - 84, c - 84, c + 84, c + 84], fill=O); d.ellipse([c - 40, c - 40, c + 40, c + 40], fill=B)
    return im.resize((t, t), Image.LANCZOS)
m = np.array(tile(), float); a = np.tile(m, (6, 6, 1))
for i in range(6):
    for j in range(6): a[i * t:(i + 1) * t, j * t:(j + 1) * t] *= rng.uniform(.95, 1.02)
save('maiolica', a + (fbm(20, 601) * 5)[..., None], 70)

# marmo Calacatta: fondo caldo, vene grigie larghe e sfumate, qualche filo d'oro
base = ramp(.5 + fbm(110, 701) * .2, [(0, (226, 223, 219)), (.6, (244, 242, 239)), (1, (252, 251, 249))])
larghe = veins(150, 731, .1, 120) * np.clip(.35 + fbm(90, 771) * .75, 0, 1); fini = veins(120, 751, .014, 110) * np.clip(.45 + fbm(60, 772) * .7, 0, 1) + veins(48, 761, .012, 60) * .4 * np.clip(fbm(50, 773) * .9, 0, 1)
a = base - larghe[..., None] * np.array([92, 90, 86]) - np.clip(fini, 0, 1)[..., None] * np.array([150, 147, 141])
v = veins(135, 781, .012, 120) * np.clip(-.05 + fbm(70, 774) * .9, 0, 1)
save('calacatta', a + np.clip(v, 0, 1)[..., None] * (np.array([190, 146, 82]) - a) * .8, 82)

# ---- disegno a matita chiara su fondo blu dalla foto del bagno
src = Image.open(IMG / 'bagno.webp').convert('RGB').resize((2560, 1440), Image.LANCZOS)
g = np.array(src.convert('L'), float) / 255
def contorni(sigma, soglia, minimo):
    """Contorni sottili (massimi del gradiente) senza i puntini più corti di `minimo` pixel."""
    f = gaussian_filter(g, sigma); gy, gx = np.gradient(f); m = np.hypot(gx, gy)
    n = m + 1e-9; y, x = np.mgrid[0:g.shape[0], 0:g.shape[1]].astype(float)
    piu = map_coordinates(m, [y + gy / n, x + gx / n], order=1); meno = map_coordinates(m, [y - gy / n, x - gx / n], order=1)
    e = (m >= piu) & (m > meno) & (m > soglia)
    lab, k = label(e, np.ones((3, 3))); dim = np.bincount(lab.ravel()); dim[0] = 0
    return np.where(dim[lab] >= minimo, np.clip(.45 + m / m.max() * 1.6, 0, 1), 0)
lines = np.maximum(contorni(3.4, .0055, 100), contorni(2.2, .018, 60) * .8)
lines = np.clip(gaussian_filter(lines, .75) * 2.1, 0, 1)
tone = np.clip(g, 0, 1) ** 1.4
H, W = g.shape
bg = np.array([12, 27, 60.]); fg = np.array([226, 205, 164.])
a = bg + tone[..., None] * np.array([12, 19, 34]) + lines[..., None] * (fg - bg) * .92
y, x = np.mgrid[0:H, 0:W]
grid = ((x % 120 == 0) | (y % 120 == 0))
a = np.where(grid[..., None], a + 9, a)
Image.fromarray(np.clip(a, 0, 255).astype('uint8')).save(IMG / 'disegno-bagno.webp', quality=60, method=6)
print('fatto')
