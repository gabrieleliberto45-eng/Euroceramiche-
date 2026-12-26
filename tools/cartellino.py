#!/usr/bin/env python3
"""Cartellino A5 con codice QR per le recensioni: python3 tools/cartellino.py  (serve `pip install segno`, più Playwright per il PDF)
Il QR usa CONFIG.googleRecensioni di assets/js/site.js; finché è vuoto apre la ricerca su Google Maps e il file si chiama "-prova"."""
import pathlib
import re
import subprocess

import segno

ROOT = pathlib.Path(__file__).resolve().parent.parent
diretto = re.search(r"googleRecensioni: '([^']*)'", (ROOT / 'assets/js/site.js').read_text()).group(1)
link = diretto or 'https://www.google.com/maps/search/?api=1&query=Euroceramiche+Niscemi'
qr = segno.make(link, error='q', micro=False).svg_inline(border=0, dark='#0a1733', light=None, omitsize=True)
STELLA = '<svg viewBox="0 0 24 24"><path fill="currentColor" d="M12 2.8l2.8 5.9 6.4.8-4.7 4.5 1.2 6.4L12 17.3l-5.7 3.1 1.2-6.4L2.8 9.5l6.4-.8z"/></svg>'
CUBO = '<svg viewBox="0 0 86.6 100" fill="none" stroke="currentColor" stroke-width="6" stroke-linejoin="round"><path d="M43.3 4L83 27V73L43.3 96L3.6 73V27Z M3.6 27L43.3 50L83 27 M43.3 50V96"/></svg>'

# fondo a cubi: esagoni a tre facce, lo stesso modulo del sito
u = 11.0
w = u * 1.732
FACCE = [([(0, -u), (w / 2, -u / 2), (0, 0), (-w / 2, -u / 2)], .085),
         ([(-w / 2, -u / 2), (0, 0), (0, u), (-w / 2, u / 2)], .045),
         ([(w / 2, -u / 2), (0, 0), (0, u), (w / 2, u / 2)], .015)]
cubi = ''
for r in range(-1, 16):
    for c in range(-1, 10):
        x, y = c * w + (r % 2) * w / 2, r * u * 1.5
        t = 1 + ((c * 7 + r * 13) % 5) * .28
        for punti, o in FACCE:
            d = ' L'.join(f'{x + a:.2f} {y + b:.2f}' for a, b in punti)
            cubi += f'<path d="M{d}Z" fill="#7f9fe0" fill-opacity="{o * t:.3f}"/>'

CSS = '''
@font-face{font-family:M;src:url(../assets/fonts/marcellus.woff2)}
@font-face{font-family:H;src:url(../assets/fonts/hanken-grotesk.woff2);font-weight:100 900}
@page{size:148mm 210mm;margin:0}
*{margin:0;box-sizing:border-box}
body{position:relative;width:148mm;height:210mm;overflow:hidden;background:#0a1733;color:#f0ece4;font:400 13.5pt/1.45 H;print-color-adjust:exact;-webkit-print-color-adjust:exact}
.fondo{position:absolute;inset:0;width:100%;height:100%}
main{position:relative;height:100%;padding:14mm 14mm 13mm;display:grid;grid-template-rows:auto auto 1fr auto;justify-items:center;text-align:center}
.logo{display:flex;align-items:center;gap:3.5mm;text-align:left;color:#cfa968}
.logo svg{width:10mm}
.logo b{display:block;font-size:13pt;letter-spacing:.13em;line-height:1.2;color:#f0ece4}
.logo i{display:block;font-size:10pt;line-height:1.2;color:#b0bfd9}
h1{font:400 33pt/1.1 M;margin-top:12mm}
.qr{align-self:center;display:grid;gap:6mm;justify-items:center;padding:10mm 10mm 7mm;background:#f0ece4;border-radius:1.5mm}
.qr>svg{width:64mm;height:64mm;display:block}
.stelle{display:flex;gap:1.6mm}
.stelle span{display:grid;place-items:center;width:9mm;height:10.4mm;background:#122a5c;color:#cfa968;clip-path:polygon(50% 0,100% 25%,100% 75%,50% 100%,0 75%,0 25%)}
.stelle svg{width:4.6mm}
p b{font-weight:600}
'''
STELLE = f'<span>{STELLA}</span>' * 5
html = f'''<!doctype html><html lang="it"><meta charset="utf-8"><title>Cartellino recensioni</title><style>{CSS}</style>
<svg class="fondo" viewBox="0 0 148 210" preserveAspectRatio="none">{cubi}</svg>
<main><div class="logo">{CUBO}<span><b>EUROCERAMICHE</b><i>progettare insieme</i></span></div>
<h1>Com’è andata<br>con noi?</h1>
<div class="qr">{qr}<div class="stelle">{STELLE}</div></div>
<p><b>Inquadrate il codice con la fotocamera</b><br>e raccontatelo su Google. Bastano due righe.</p></main></html>'''

dove = ROOT / 'cartellino'
dove.mkdir(exist_ok=True)
nome = 'cartellino-recensioni' + ('' if diretto else '-prova')
(dove / 'cartellino.html').write_text(html, encoding='utf-8')
JS = '''
const { chromium } = require('playwright');
(async () => {
  const [dove, nome] = process.argv.slice(1), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 559, height: 794 }, deviceScaleFactor: 3 });
  await p.goto('file://' + dove + '/cartellino.html'); await p.evaluate(() => document.fonts.ready);
  await p.pdf({ path: dove + '/' + nome + '.pdf', printBackground: true, preferCSSPageSize: true });
  await p.screenshot({ path: dove + '/' + nome + '.png' }); await b.close();
})();
'''
subprocess.run(['node', '-e', JS, str(dove), nome], check=True)
print('fatto', nome, '->', link)
