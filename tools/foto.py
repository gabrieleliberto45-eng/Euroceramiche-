#!/usr/bin/env python3
"""Prepara le foto provvisorie (stock Pexels) alla definizione giusta per gli schermi ad alta densità.

Uso:  python3 tools/foto.py      (scarica gli originali da images.pexels.com; richiede Pillow)
Quando arriveranno le foto vere dello showroom basta sostituire i file in assets/img con lo stesso nome.
"""
import io, sys, urllib.request
from pathlib import Path
from PIL import Image, ImageFilter

IMG = Path(__file__).resolve().parent.parent / 'assets' / 'img'
# nome, id Pexels, ritaglio (x0, y0, x1, y1 in frazioni), misura finale
QUADRE = [('faccia-arredo', 6207947, (.17, .06, 1, 1)), ('faccia-rivestimenti', 6585758, (.22, 0, .92, 1)),
          ('faccia-pavimenti', 7587861, (.24, 0, .94, 1)), ('faccia-sanitari', 32168954, (.1, 0, .82, 1))]


def prendi(n, w=3200):
    r = urllib.request.Request(f'https://images.pexels.com/photos/{n}/pexels-photo-{n}.jpeg?auto=compress&cs=srgb&w={w}&q=92', headers={'User-Agent': 'Mozilla/5.0'})
    return Image.open(io.BytesIO(urllib.request.urlopen(r, timeout=60).read())).convert('RGB')


def ritaglia(im, box, rapporto):
    W, H = im.size; x0, y0, x1, y1 = box[0] * W, box[1] * H, box[2] * W, box[3] * H
    w, h = x1 - x0, y1 - y0
    if w / h > rapporto: d = (w - h * rapporto) / 2; x0 += d; x1 -= d
    else: d = (h - w / rapporto) / 2; y0 += d; y1 -= d
    return im.crop(tuple(round(v) for v in (x0, y0, x1, y1)))


def salva(im, nome, w, h, q=84):
    im.resize((w, h), Image.LANCZOS).filter(ImageFilter.UnsharpMask(.8, 45, 2)).save(IMG / f'{nome}.webp', quality=q, method=6)


if __name__ == '__main__':
    for nome, n, box in QUADRE:
        im = ritaglia(prendi(n), box, 1); print(nome, im.size)
        salva(im, nome, 1600, 1600); salva(im, nome + '-p', 640, 640, 74)      # -p: versione leggera, compare subito nella scena 3D
    im = ritaglia(prendi(6207947), (0, 0, 1, 1), 16 / 9); print('bagno', im.size)
    salva(im, 'bagno', 2560, 1440); salva(im, 'bagno-900', 1200, 675, 80)
