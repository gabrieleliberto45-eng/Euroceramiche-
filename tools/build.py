#!/usr/bin/env python3
"""Genera le pagine del sito Euroceramiche (header, footer e modulo condivisi).

Uso:  python3 tools/build.py        (dalla cartella principale del repository)
Le pagine HTML generate vanno pubblicate così come sono: nessun build lato server.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------- icone
CUBO = 'M12 2.5l8.5 4.75v9.5L12 21.5l-8.5-4.75v-9.5z M3.5 7.25L12 12l8.5-4.75 M12 12v9.5'
CUBE = f'<svg viewBox="0 0 24 24" aria-hidden="true"><path d="{CUBO}" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/></svg>'
ICONS = {
    'arrow': '<path d="M4 12h16M14 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',
    'phone': '<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
    'mail': '<g fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14"/><path d="M3 7l9 6 9-6"/></g>',
    'pin': '<g fill="none" stroke="currentColor" stroke-width="1.6"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></g>',
    'ig': '<g fill="none" stroke="currentColor" stroke-width="1.6"><rect x="3.5" y="3.5" width="17" height="17" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".7" fill="currentColor"/></g>',
    'wa': '<path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2c-1.5 0-3-.4-4.3-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1-.7-.3-1.4-.7-2-1.3-.5-.5-1-1.1-1.3-1.7-.1-.2 0-.4.1-.5l.4-.5.3-.5v-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3c-.3.3-1 1-1 2.3s1 2.7 1.2 2.9c.1.2 2 3.1 4.9 4.3 1.8.7 2.5.8 3.4.7.6-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.5-.3z"/>',
    'fb': '<path fill="currentColor" d="M13.6 21v-7.9h2.7l.4-3.1h-3.1V8c0-.9.3-1.5 1.6-1.5h1.6V3.7c-.3 0-1.3-.1-2.4-.1-2.4 0-4 1.4-4 4.1V10H7.7v3.1h2.7V21z"/>',
    'tt': '<path fill="currentColor" d="M15.9 3h-3v12.1a2.6 2.6 0 1 1-2.6-2.6c.3 0 .5 0 .8.1V9.5a5.7 5.7 0 1 0 4.8 5.6V8.9a7 7 0 0 0 4.1 1.3v-3a4.1 4.1 0 0 1-4.1-4.2z"/>',
    'star': '<path fill="currentColor" d="M12 2.8l2.8 5.9 6.4.8-4.7 4.5 1.2 6.4L12 17.3l-5.7 3.1 1.2-6.4L2.8 9.5l6.4-.8z"/>',
    'check': '<path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>',
}
def ic(name, cls=''):
    cls = cls or ('freccia' if name == 'arrow' else '')
    c = f' class="{cls}"' if cls else ''
    return f'<svg{c} viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'

SOCIAL = [('ig', 'Instagram', 'https://www.instagram.com/euroceramicheniscemi/', '@euroceramicheniscemi'),
          ('fb', 'Facebook', 'https://www.facebook.com/profile.php?id=100091264630040', 'Euroceramiche Niscemi'),
          ('tt', 'TikTok', 'https://www.tiktok.com/@euroceramiche', '@euroceramiche')]
SOCIAL_ICONE = '<ul class="social" aria-label="Seguiteci">' + ''.join(f'<li><a href="{u}" target="_blank" rel="noopener" aria-label="{n}: {t}">{ic(i)}</a></li>' for i, n, u, t in SOCIAL) + '</ul>'

LOGO = f'{CUBE}<span><b>EUROCERAMICHE</b><small>progettare insieme</small></span>'

NAV = [('index.html', 'Home'), ('chi-siamo.html', 'Chi siamo'), ('arredo-bagno.html', 'Arredo bagno'),
       ('pavimenti-rivestimenti.html', 'Pavimenti e rivestimenti'), ('sanitari-rubinetteria.html', 'Sanitari e rubinetteria'),
       ('servizi.html', 'Servizi'), ('contatti.html', 'Contatti')]

BRANDS_BAGNO = ['Palombini', 'Royo', 'Blue Life', 'Vica', 'Eban', 'Legno Bagno', 'Global Trade', 'Progetto Idea Stella']
BRANDS_RUB = ['Carlo Frattini', 'Mamoli', 'Morini', 'Keller Taps', 'Gattoni', 'Paffoni', 'CSA', 'New Flag', 'Azzurra']
BRANDS_CER = ['Imola', 'Dado Ceramica', 'Herberia', 'FAP', 'Faetano', 'Flab']

def brands(lst):
    return '<ul class="brands">' + ''.join(f'<li>{b}</li>' for b in lst) + '</ul>'

def img(src, alt, w, h, cls='', lazy=True, srcset=None, sizes=None):
    extra = f' srcset="{srcset}" sizes="{sizes}"' if srcset else ''
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img src="assets/img/{src}"{extra} alt="{alt}" width="{w}" height="{h}"{load}>'

def esa(src, alt, w, h, pos='', **k):
    """Foto a esagono (la sagoma del cubo) con il contorno in ottone che si disegna."""
    foto = img(src, alt, w, h, **k)
    if pos: foto = foto.replace('<img ', f'<img style="object-position:{pos}" ')
    return f'<div class="esa"><svg viewBox="0 0 86.6 100" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="M43.3 0L86.6 25V75L43.3 100L0 75V25Z"/></svg><div class="esa-foto">{foto}</div></div>'

def punti(voci):
    return '<ul class="list">' + ''.join(f'<li>{ic("check")}<span>{v}</span></li>' for v in voci) + '</ul>'

# ---- disegni in assonometria (stesso angolo del cubo)
def P(i, j, k=0, u=20, cx=75, cy=95):
    return f'{cx + (i - j) * .866 * u:.1f},{cy + (i + j) * .5 * u - k * u:.1f}'
def box(i0, i1, j0, j1, k0, k1, t='t', l='l', r='r'):
    su = ' '.join([P(i0, j0, k1), P(i1, j0, k1), P(i1, j1, k1), P(i0, j1, k1)])
    sx = ' '.join([P(i0, j1, k0), P(i1, j1, k0), P(i1, j1, k1), P(i0, j1, k1)])
    dx = ' '.join([P(i1, j0, k0), P(i1, j1, k0), P(i1, j1, k1), P(i1, j0, k1)])
    return f'<polygon class="{l}" points="{sx}"/><polygon class="{r}" points="{dx}"/><polygon class="{t}" points="{su}"/>'
def gruppo(contenuto, k=0, x=0, y=0):
    return f'<g style="--k:{k};--x:{x}px;--y:{y}px">{contenuto}</g>'
def iso(*gruppi):
    return '<svg class="iso" viewBox="0 0 150 150" aria-hidden="true">' + ''.join(gruppi) + '</svg>'
def linee(*pts):
    return f'<polyline class="n" points="{" ".join(pts)}"/>'

ISO_CONSEGNA = iso(gruppo(box(-1.6, 1.6, -1.6, 1.6, -1, -.75, 't', 'l', 'r'), 0, 0, 20),
    gruppo(box(-1.4, 0, -1.4, 0, -.75, .65), 1, -30, -18), gruppo(box(.1, 1.4, -1.4, 0, -.75, .45), 2, 30, -18),
    gruppo(box(-1.4, 1.4, .1, 1.4, -.75, .3), 3, -30, 18), gruppo(box(-.7, .6, -1.2, .1, .65, 1.75, 'o', 'ol', 'or'), 5, 0, -46))
ISO_PREVENTIVO = iso(gruppo(box(-1.5, 1.5, -1.5, 1.5, -1, -.8), 0, 0, 24), gruppo(box(-1.5, 1.5, -1.5, 1.5, -.3, -.1), 1, 0, 4),
    gruppo(box(-1.5, 1.5, -1.5, 1.5, .4, .6, 'o', 'ol', 'or') + linee(P(-1, -.9, .6), P(.9, -.9, .6)) + linee(P(-1, -.2, .6), P(.9, -.2, .6)) + linee(P(-1, .5, .6), P(.1, .5, .6)), 2, 0, -24))
ISO_RENDER = iso(gruppo(''.join(linee(*l) for l in [
        (P(-1.5, 1.5, -1.5), P(1.5, 1.5, -1.5), P(1.5, -1.5, -1.5), P(1.5, -1.5, 1.5), P(-1.5, -1.5, 1.5), P(-1.5, 1.5, 1.5), P(-1.5, 1.5, -1.5)),
        (P(-1.5, 1.5, 1.5), P(1.5, 1.5, 1.5), P(1.5, -1.5, 1.5)), (P(1.5, 1.5, 1.5), P(1.5, 1.5, -1.5))]), 0),
    gruppo(box(-1.5, 0, 0, 1.5, -1.5, 0), 1, -26, 14), gruppo(box(.05, 1.5, 0, 1.5, -1.5, 0), 2, 0, 28), gruppo(box(.05, 1.5, -1.5, -.05, -1.5, 0), 3, 26, 14),
    gruppo(box(.05, 1.5, 0, 1.5, .05, 1.5, 'o', 'ol', 'or'), 5, 0, -34))
ISO_ASSISTENZA = iso(gruppo(box(-1.7, 0, -.85, .85, -1, .7), 0, -34, -20), gruppo(box(.05, 1.75, -.85, .85, -1, .7, 'o', 'ol', 'or'), 1, 34, 20))

# ---------------------------------------------------------------- blocchi condivisi
def head(title, desc, extra=''):
    return f'''<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#0a1733">
<meta property="og:type" content="website">
<meta property="og:locale" content="it_IT">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="assets/img/hero.webp">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'><rect width='24' height='24' fill='%230a1733'/><path d='M12 4l7 3.9v8.2L12 20l-7-3.9V7.9z M5 7.9L12 12l7-4.1 M12 12v8' fill='none' stroke='%23cfa968' stroke-width='1.4' stroke-linejoin='round'/></svg>">
<link rel="preload" href="assets/fonts/hanken-grotesk.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="assets/fonts/marcellus.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face {{ font-family: "Hanken Grotesk"; src: url(assets/fonts/hanken-grotesk.woff2) format("woff2"); font-weight: 100 900; font-style: normal; font-display: swap; }}
@font-face {{ font-family: "Marcellus"; src: url(assets/fonts/marcellus.woff2) format("woff2"); font-weight: 400; font-style: normal; font-display: swap; }}
</style>
<link rel="stylesheet" href="assets/css/site.css">
{extra}</head>
<body>
<script>(function(d){{d.classList.add('js');var c=matchMedia('(prefers-reduced-motion: reduce)').matches;if(!c&&innerHeight>=480){{d.classList.add('fx');try{{var k=document.createElement('canvas');if(k.getContext('webgl2'))d.classList.add('tre')}}catch(e){{}}}}try{{if(c||sessionStorage.getItem('ec-splash'))d.classList.add('splash-done');else sessionStorage.setItem('ec-splash','1')}}catch(e){{}}}})(document.documentElement)</script>
<div class="splash" aria-hidden="true"><div class="splash-in"><svg class="splash-cube" viewBox="0 0 24 24"><path pathLength="1" d="{CUBO}" fill="none" stroke="currentColor" stroke-width=".8" stroke-linejoin="round"/></svg><p class="splash-name">EUROCERAMICHE</p><p class="splash-tag">progettiamo insieme</p></div></div>
<a class="skip" href="#main">Vai al contenuto</a>
'''

def header(active):
    links = ''.join(f'<a href="{h}"{" aria-current=\"page\"" if h == active else ""}>{t}</a>' for h, t in NAV)
    return f'''<header class="header">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Euroceramiche, home">{LOGO}</a>
    <nav class="nav" id="nav" aria-label="Principale">
      {links}
      <a class="btn" href="contatti.html#preventivo">Preventivo gratuito</a>
    </nav>
    <a class="btn" href="contatti.html#preventivo">Preventivo gratuito</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="Apri il menu">
      <svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"><path class="l1" d="M3 8.5h18"/><path class="l2" d="M3 15.5h18"/></svg>
    </button>
  </div>
</header>
<main id="main">
'''

FOOTER = f'''</main>
<footer class="footer">
  <div class="wrap">
    <div class="footer-grid">
      <div class="footer-brand">
        <a class="logo" href="index.html" aria-label="Euroceramiche, home">{LOGO}</a>
        <p>Arredo bagno, pavimenti, rivestimenti, sanitari e rubinetteria. Lo showroom è a Niscemi, al servizio di Niscemi, Gela e dintorni.</p>
        {SOCIAL_ICONE}
      </div>
      <div>
        <h2>Prodotti</h2>
        <ul><li><a href="arredo-bagno.html">Arredo bagno</a></li><li><a href="pavimenti-rivestimenti.html">Pavimenti e rivestimenti</a></li><li><a href="sanitari-rubinetteria.html">Sanitari e rubinetteria</a></li></ul>
      </div>
      <div>
        <h2>Azienda</h2>
        <ul><li><a href="index.html">Home</a></li><li><a href="chi-siamo.html">Chi siamo</a></li><li><a href="servizi.html">Servizi</a></li><li><a href="contatti.html">Contatti e orari</a></li><li><a href="contatti.html#preventivo">Preventivo gratuito</a></li><li><a href="contatti.html#appuntamento">Prenotate un appuntamento</a></li><li><a href="contatti.html#recensioni">Lasciate una recensione</a></li></ul>
      </div>
      <div>
        <h2>Contatti</h2>
        <ul>
          <li><a href="contatti.html">Via Paolo VI, 27, Niscemi (CL)</a></li>
          <li><a href="tel:+390933953210" data-tel="phone">+39 0933 953210</a></li>
          <li><a href="tel:+393203513244" data-tel="mobile">+39 320 351 3244</a></li>
          <li><a href="mailto:infoeuroceramiche@gmail.com" data-mail>infoeuroceramiche@gmail.com</a></li>
        </ul>
      </div>
    </div>
  </div>
  <p class="insegna" aria-hidden="true">EUROCERAMICHE</p>
  <div class="wrap">
    <div class="footer-legal">
      <span>© <span data-year>2026</span> Euroceramiche di Di Giovanni Donatella, Via Paolo VI, 27, 93015 Niscemi (CL), P.IVA 01619090853</span>
      <span>Foto: Pexels</span>
      <a href="privacy.html">Privacy e cookie</a>
    </div>
  </div>
</footer>
<a class="wa-float" href="https://wa.me/393919113023" data-wa="Buongiorno, vorrei qualche informazione." target="_blank" rel="noopener" aria-label="Scrivici su WhatsApp">{ic('wa')}</a>
<nav class="mbar" aria-label="Azioni rapide">
  <a href="tel:+390933953210" data-tel="phone">{ic('phone')} Chiama</a>
  <a class="wa" href="https://wa.me/393919113023" data-wa="Buongiorno, vorrei qualche informazione." target="_blank" rel="noopener">{ic('wa')} WhatsApp</a>
  <a class="main" href="contatti.html#preventivo">Preventivo</a>
</nav>
<div class="toast" role="status" aria-live="polite"></div>
<script src="assets/js/site.js" defer onerror="document.documentElement.className=''"></script>
<script src="assets/js/viaggio.js" defer onerror="document.documentElement.classList.remove('tre');dispatchEvent(new Event('viaggio-pronto'))"></script>
</body>
</html>
'''

def quote_form(prefill=''):
    opts = ['Arredo bagno', 'Pavimenti', 'Rivestimenti', 'Sanitari e rubinetteria', 'Accessori', 'Progetto e rendering 3D', 'Ristrutturazione completa']
    options = ''.join(f'<option{" selected" if o == prefill else ""}>{o}</option>' for o in opts)
    amb = ''.join(f'<label class="choice"><input type="checkbox" name="ambienti" value="{a}"><span>{a}</span></label>' for a in ['Bagno', 'Cucina', 'Soggiorno', 'Camere', 'Esterni'])
    return f'''<section class="section con-cubi" id="preventivo" data-tessere>
    <div class="wrap quote">
      <div class="quote-aside" data-reveal>
        <h2>Richiedete il vostro preventivo gratuito.</h2>
        <p class="lead">Bastano nome e telefono: un consulente vi ricontatta nel minor tempo possibile.</p>
        <ul>
          <li>{ic('check')}<span>Gratuito e senza impegno</span></li>
          <li>{ic('check')}<span>Progetto e rendering 3D per chi acquista</span></li>
          <li>{ic('check')}<span>Consegna a domicilio inclusa nel prezzo</span></li>
        </ul>
      </div>
      <form class="form" data-quote-form novalidate data-reveal style="--i:1">
        <div class="form-row">
          <div class="field"><label for="q-nome">Nome e cognome</label><input id="q-nome" name="nome" autocomplete="name" required aria-describedby="e-nome"><span class="error" id="e-nome">Scrivete il vostro nome.</span></div>
          <div class="field"><label for="q-tel">Telefono</label><input id="q-tel" name="telefono" type="tel" inputmode="tel" autocomplete="tel" required aria-describedby="e-tel"><span class="error" id="e-tel">Scrivete un numero di telefono valido.</span></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="q-interesse">Mi interessa</label><select id="q-interesse" name="interesse">{options}</select></div>
          <div class="field"><label for="q-comune">Comune</label><input id="q-comune" name="comune" autocomplete="address-level2" placeholder="Es. Niscemi"></div>
        </div>
        <fieldset><legend class="legend">Ambienti</legend><div class="choices">{amb}</div></fieldset>
        <div class="field"><label for="q-mq">Metri quadri, se li conoscete</label><input id="q-mq" name="mq" inputmode="decimal"></div>
        <div class="field"><label for="q-msg">Messaggio</label><textarea id="q-msg" name="messaggio" aria-describedby="h-msg"></textarea><span class="hint" id="h-msg">Stile, colori, tempi: tutto quello che ci aiuta a capire il progetto.</span></div>
        <div class="consent-wrap"><label class="consent"><input type="checkbox" name="privacy" required aria-describedby="e-priv"> <span>Ho letto l'<a href="privacy.html">informativa privacy</a> e acconsento a essere ricontattato.</span></label><span class="error" id="e-priv">Serve il consenso per potervi ricontattare.</span></div>
        <div class="submit">
          <button class="btn" type="submit" value="whatsapp">{ic('wa')} Invia su WhatsApp</button>
          <button class="btn btn--linea" type="submit" value="email">{ic('mail')} Invia via email</button>
          <small>Si apre WhatsApp o l'email con il messaggio già scritto: basta premere invia.</small>
        </div>
      </form>
    </div>
  </section>
'''

# ---- recensioni del sito: solo quelle vere, arrivate da clienti veri (il messaggio WhatsApp o l'email va conservato).
# Si pubblicano tutte, anche le meno belle: scegliere solo le migliori è vietato (Codice del consumo). Finché la lista è vuota non si vede nulla.
# Esempio: ('Maria R.', 'Niscemi', 'gennaio 2027', 5, 'Testo scritto dal cliente.'),
RECENSIONI = []

def stelle(n):
    return f'<span class="voto" role="img" aria-label="{n} su 5">' + ''.join(ic('star', '' if k < n else 'spenta') for k in range(5)) + '</span>'

def recensioni(chiaro=False):
    voti = ''.join(f'<label><input type="radio" name="voto" value="{n}" required><span>{ic("star")}<b class="sr">{n} su 5</b></span></label>' for n in range(1, 6))
    schede = ''.join(f'<li>{stelle(v)}<blockquote>{t}</blockquote><p><b>{n}</b>, {c}<br>{q}</p></li>' for n, c, q, v, t in RECENSIONI)
    lista = f'''<div class="wrap"><ul class="recensioni-lista" data-reveal>{schede}</ul>
      <p class="recensioni-nota">Recensioni inviate da clienti dello showroom. Le controlliamo una per una e pubblichiamo anche quelle critiche.</p></div>''' if RECENSIONI else ''
    return f'''  <section class="section recensioni{" su-chiaro" if chiaro else " con-cubi"}" id="recensioni" data-tessere>
    {lista}<div class="wrap quote">
      <div class="quote-aside" data-reveal>
        <h2>Com’è andata con noi?</h2>
        <p class="lead">Se avete scelto da noi il bagno o i pavimenti, raccontatelo: aiuta chi sta scegliendo adesso.</p>
        <a class="btn" href="https://search.google.com/local/writereview?placeid=ChIJN63tCegGERMRN8OJNcPewUs" data-google target="_blank" rel="noopener">{ic('star')} Recensiteci su Google</a>
        <p class="nota">Serve un account Google. Se non l’avete, scrivetela qui: ci arriva come messaggio.</p>
      </div>
      <form class="form" data-review-form novalidate data-reveal style="--i:1">
        <fieldset class="field"><legend class="legend">Il vostro voto</legend><div class="stelle">{voti}</div><span class="error">Scegliete da una a cinque stelle.</span></fieldset>
        <div class="field"><label for="r-testo">La vostra recensione</label><textarea id="r-testo" name="testo" required aria-describedby="e-r-testo"></textarea><span class="error" id="e-r-testo">Scrivete qualche parola.</span></div>
        <div class="form-row">
          <div class="field"><label for="r-nome">Nome</label><input id="r-nome" name="nome" autocomplete="given-name" required aria-describedby="e-r-nome"><span class="error" id="e-r-nome">Scrivete il vostro nome.</span></div>
          <div class="field"><label for="r-comune">Comune</label><input id="r-comune" name="comune" autocomplete="address-level2" placeholder="Es. Gela"></div>
        </div>
        <div class="consent-wrap"><label class="consent"><input type="checkbox" name="privacy" required aria-describedby="e-r-priv"> <span>Ho letto l'<a href="privacy.html">informativa privacy</a> e potete pubblicare la recensione sul sito con nome e comune.</span></label><span class="error" id="e-r-priv">Senza il vostro consenso non possiamo pubblicarla.</span></div>
        <div class="submit">
          <button class="btn" type="submit" value="whatsapp">{ic('wa')} Invia su WhatsApp</button>
          <button class="btn btn--linea" type="submit" value="email">{ic('mail')} Invia via email</button>
          <small>Si apre WhatsApp o l'email con il testo già scritto: basta premere invia.</small>
        </div>
      </form>
    </div>
  </section>
'''

# ---- appuntamenti: giorni e ore li calcola site.js da CONFIG.appuntamenti
def appuntamento():
    temi = ''.join(f'<option>{t}</option>' for t in ['Arredo bagno', 'Pavimenti', 'Rivestimenti', 'Sanitari e rubinetteria', 'Progetto in 3D', 'Altro'])
    return f'''  <section class="section con-cubi" id="appuntamento" data-tessere>
    <div class="wrap quote">
      <div class="quote-aside" data-reveal>
        <h2>Prenotate una visita in showroom.</h2>
        <p class="lead">Scegliete giorno e ora: un consulente vi dedica il tempo che serve, con i materiali davanti.</p>
        <ul>
          <li>{ic('check')}<span>Portate misure, foto o la piantina, se le avete</span></li>
          <li>{ic('check')}<span>Gratis e senza impegno</span></li>
        </ul>
      </div>
      <form class="form agenda" data-agenda novalidate data-reveal style="--i:1">
        <noscript><p>Per prenotare chiamate lo +39 0933 953210.</p></noscript>
        <div class="agenda-scelta">
          <fieldset class="field" data-giorni><legend class="legend">Giorno</legend>
            <div class="mese"><button type="button" data-mese="-1" aria-label="Mese precedente">{ic('arrow')}</button><b aria-live="polite"></b><button type="button" data-mese="1" aria-label="Mese successivo">{ic('arrow')}</button></div>
            <div class="settimana" aria-hidden="true"><span>L</span><span>M</span><span>M</span><span>G</span><span>V</span><span>S</span><span>D</span></div>
            <div class="giorni"></div><span class="error">Scegliete un giorno.</span></fieldset>
          <fieldset class="field" data-ore><legend class="legend">Ora</legend><div class="ore" aria-live="polite"></div><span class="error">Scegliete un orario.</span></fieldset>
        </div>
        <div class="form-row">
          <div class="field"><label for="a-nome">Nome e cognome</label><input id="a-nome" name="nome" autocomplete="name" maxlength="80" required aria-describedby="e-a-nome"><span class="error" id="e-a-nome">Scrivete il vostro nome.</span></div>
          <div class="field"><label for="a-tel">Telefono</label><input id="a-tel" name="telefono" type="tel" inputmode="tel" autocomplete="tel" maxlength="20" required aria-describedby="e-a-tel"><span class="error" id="e-a-tel">Scrivete un numero di telefono valido.</span></div>
        </div>
        <div class="form-row">
          <div class="field"><label for="a-tema">Di cosa parliamo</label><select id="a-tema" name="argomento">{temi}</select></div>
          <div class="field"><label for="a-note">Note, se servono</label><input id="a-note" name="note" maxlength="300"></div>
        </div>
        <input class="trappola" name="sito" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="consent-wrap"><label class="consent"><input type="checkbox" name="privacy" required aria-describedby="e-a-priv"> <span>Ho letto l'<a href="privacy.html">informativa privacy</a> e acconsento a essere ricontattato.</span></label><span class="error" id="e-a-priv">Serve il consenso per fissare l’appuntamento.</span></div>
        <p class="riepilogo" aria-live="polite"></p>
        <div class="submit">
          <button class="btn" type="submit" value="whatsapp" data-richiesta>{ic('wa')} Chiedete su WhatsApp</button>
          <button class="btn btn--linea" type="submit" value="email" data-richiesta>{ic('mail')} Chiedete via email</button>
          <button class="btn" type="submit" value="agenda" data-diretta hidden>Prenotate</button>
          <small data-richiesta>Si apre il messaggio già scritto: inviatelo e vi confermiamo l’orario.</small>
        </div>
      </form>
    </div>
  </section>
'''

def page_head(crumb, title, lead, image=None, alt='', pos='', scena=''):
    if image:
        foto = img(image, alt, 1600, 900, lazy=False)
        if pos: foto = foto.replace('<img ', f'<img style="object-position:{pos}" ')
        foto = f'<div class="page-foto">{foto}<div class="velo"></div></div>'
    return f'''  <section class="page-head{"" if image else " page-head--breve con-cubi"}"{f' data-scena="{scena}"' if scena else ""}>
    {foto if image else ""}
    <div class="wrap">
      <nav class="crumbs" aria-label="Percorso" data-reveal><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{crumb}</span></nav>
      <h1>{title}</h1>
      <p class="lead" data-reveal style="--i:4">{lead}</p>
    </div>
  </section>
'''

def cta_band(title, text, href='contatti.html#preventivo', label='Contattateci'):
    return f'''  <section class="section su-blu con-cubi" data-tessere>
    <div class="wrap band">
      <h2>{title}</h2>
      <p class="lead" data-reveal>{text}</p>
      <a class="btn" href="{href}" data-reveal style="--i:1">{label} {ic('arrow')}</a>
    </div>
  </section>
'''

SERVICES = f'''<div class="services">
        <div class="service">{ISO_RENDER}<h3>Progetto e rendering 3D</h3><p>Immagini realistiche dei vostri ambienti, gratis per chi acquista da noi.</p></div>
        <div class="service">{ISO_PREVENTIVO}<h3>Preventivi gratuiti</h3><p>Chiari e senza impegno, per confrontare le soluzioni con calma.</p></div>
        <div class="service">{ISO_CONSEGNA}<h3>Consegna a domicilio</h3><p>È già compresa nel prezzo: portiamo i materiali a casa vostra.</p></div>
        <div class="service">{ISO_ASSISTENZA}<h3>Assistenza</h3><p>Lo stesso consulente vi segue prima, durante e dopo l'acquisto.</p></div>
      </div>'''

# ---- abbinamenti: colori delle tre facce del cubetto = parete sinistra, parete destra, pavimento
ABBINA = [
    ('calacatta', 'Calacatta, rovere e ottone', '#e4e4e6', '#cfd0d3', '#b18a5f', 'Il marmo chiaro allarga la stanza, il rovere la scalda. Un solo mobile blu notte dà carattere senza appesantire.'),
    ('blu', 'Marmo blu, travertino e ottone', '#ddd5c6', '#1e4287', '#d6c5a8', 'Una parete sola in marmo blu fa da protagonista. Travertino e intonaco restano caldi e neutri, l’ottone li lega.'),
    ('marquinia', 'Nero Marquinia, cemento e rame', '#98958f', '#242326', '#b18a5f', 'Nero e grigio stanno bene insieme se il pavimento è in legno: toglie freddezza, e il rame aggiunge luce.'),
    ('maiolica', 'Maiolica, cotto e bianco', '#e4dccb', '#2c4f8f', '#b26d4a', 'La tradizione di casa nostra: blu e ocra su una parete, cotto a terra e tutto il resto bianco, per lasciarli parlare.'),
]
def cubetto(sx, dx, pav):
    return f'<svg viewBox="0 0 46 52" aria-hidden="true"><path fill="{sx}" d="M23 26V0L0 13v26z"/><path fill="{dx}" d="M23 26V0l23 13v26z"/><path fill="{pav}" d="M23 26l23 13-23 13L0 39z"/></svg>'
def abbinamenti():
    tasti = ''.join(f'<button class="campione" type="button" data-abbina="{k}" aria-pressed="{"true" if n == 0 else "false"}">{cubetto(a, b, c)}<span>{t}</span></button>' for n, (k, t, a, b, c, _) in enumerate(ABBINA))
    note = ''.join(f'<p data-abbina="{k}"{" class=\"is-active\"" if n == 0 else ""}>{d}</p>' for n, (k, *_, d) in enumerate(ABBINA))
    return f'''  <section class="section su-chiaro abbina" id="abbinamenti" data-tessere>
    <div class="wrap abbina-griglia">
      <div class="stanza"><canvas role="img" aria-label="Un bagno disegnato in assonometria: pareti, pavimento e finiture cambiano con l'abbinamento scelto."></canvas></div>
      <div class="abbina-testo">
        <div class="prose">
          <h2>Trovate l’abbinamento giusto.</h2>
          <p class="lead" data-reveal>Toccate una combinazione: pareti, pavimento e finiture cambiano insieme.</p>
        </div>
        <div class="campioni" role="group" aria-label="Combinazioni di materiali" data-reveal style="--i:1">{tasti}</div>
        <div class="abbina-nota" aria-live="polite">{note}</div>
        <div><a class="btn" href="#preventivo" data-quote="Progetto e rendering 3D">Partiamo da questo {ic('arrow')}</a></div>
        <small>Disegno indicativo. In showroom trovate i campioni veri da accostare con le mani.</small>
      </div>
    </div>
  </section>
'''

def cantiere(link=True):
    piu = f'<a class="more" href="servizi.html">Come lavoriamo {ic("arrow")}</a>' if link else ''
    return f'''  <section class="cantiere" data-tessere aria-label="Dal disegno alla casa">
    <div class="cantiere-scena">
      <div class="cantiere-foto">{img('disegno-bagno.webp', 'Disegno a linee di un bagno con vasca al centro, doccia e mobile lavabo', 1600, 900)}{img('bagno.webp', 'Lo stesso bagno finito, con parete blu e luci calde', 1600, 900)}<canvas aria-hidden="true"></canvas></div>
      <div class="cantiere-testi">
        <h2>Dal disegno alla casa.</h2>
        <ol class="passi">
          <li><b>Le vostre misure</b><span>Partiamo dalla piantina e da come vivete lo spazio, non dal catalogo.</span></li>
          <li><b>I materiali al loro posto</b><span>Con il rendering 3D li vedete sulle vostre pareti prima di decidere.</span></li>
          <li><b>Il bagno che avevate in mente</b><span>Consegniamo tutto a domicilio e restiamo disponibili anche dopo.</span></li>
        </ol>
        {piu}
      </div>
    </div>
  </section>
'''

LOCAL_BUSINESS = '''<script type="application/ld+json">
{"@context":"https://schema.org","@type":"HomeGoodsStore","name":"Euroceramiche","slogan":"Progettare insieme","telephone":"+39 0933 953210","email":"infoeuroceramiche@gmail.com","vatID":"IT01619090853","image":"assets/img/hero.webp",
"address":{"@type":"PostalAddress","streetAddress":"Via Paolo VI, 27","addressLocality":"Niscemi","postalCode":"93015","addressRegion":"CL","addressCountry":"IT"},
"areaServed":["Niscemi","Gela"],"legalName":"Euroceramiche di Di Giovanni Donatella","vatID":"IT01619090853","sameAs":["https://www.instagram.com/euroceramicheniscemi/","https://www.facebook.com/profile.php?id=100091264630040","https://www.tiktok.com/@euroceramiche"],
"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"13:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"08:30","closes":"13:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday"],"opens":"15:00","closes":"20:00"}]}
</script>
'''

# ---------------------------------------------------------------- pagine
def tappa(da, a, h, corpo, foto, alt, v0=None, v1=None, id_='', titolo=''):
    """Un capitolo del viaggio. Senza 3D resta una normale sezione con la sua foto."""
    v = (f' data-v0="{v0}"' if v0 is not None else '') + (f' data-v1="{v1}"' if v1 is not None else '')
    return f'''<section class="tappa"{f' id="{id_}"' if id_ else ""} data-da="{da}" data-a="{a}"{v} style="--h:{h}" aria-label="{titolo}">
      <div class="tappa-foto">{img(foto, alt, 1600, 1000, lazy=da > 0)}</div>
      <div class="tappa-testo"><div class="tappa-in">{corpo}</div></div>
    </section>
    '''

def home():
    piu = lambda h, t: f'<a class="more" href="{h}">{t} {ic("arrow")}</a>'
    tasti = ''.join(f'<button class="campione" type="button" data-abbina3d="{k}" aria-pressed="{"true" if k == "blu" else "false"}">{cubetto(x, y, z)}<span>{t}</span></button>' for k, t, x, y, z, _ in ABBINA)
    capitoli = [(0, 'Inizio'), (1.45, 'Il progetto'), (2.55, 'Lo showroom'), (6.6, 'La consegna'), (7.6, 'La posa dei materiali'), (8.5, 'L’arredo'), (9.4, 'L’acqua'), (10.88, 'La casa finita')]
    guida = ''.join(f'<li><a href="#viaggio" data-vai="{v}"><span>{t}</span></a></li>' for v, t in capitoli)
    tutti = BRANDS_CER + BRANDS_BAGNO + BRANDS_RUB
    anello = lambda lst, k: f'<ul class="anello" style="--n:{len(lst)};--v:{k}">' + ''.join(f'<li style="--k:{i}">{b}</li>' for i, b in enumerate(lst)) + '</ul>'
    return (head('Euroceramiche Niscemi — Arredo bagno, pavimenti, rivestimenti e rubinetteria',
                 'Showroom Euroceramiche in Via Paolo VI a Niscemi: arredo bagno, pavimenti, rivestimenti, sanitari e rubinetteria. Preventivi e rendering 3D gratuiti, consegna a domicilio inclusa.', LOCAL_BUSINESS)
            + header('index.html') + f'''  <div class="viaggio" id="viaggio">
    {tappa(0, 1, 170, f'''<h1>Il gusto di arredare, la cura di progettare insieme.</h1>
        <p class="lead">Scorrete piano: vi portiamo dentro una casa, dal primo segno all’ultima goccia.</p>
        <div class="azioni"><a class="btn" href="#preventivo">Preventivo gratuito {ic("arrow")}</a></div>''', 'hero.webp', 'Bagno con rivestimenti in marmo e vasca', v0=0, v1=.42, titolo='Benvenuti')}
    {tappa(1, 2, 260, f'''<h2>Tutto comincia da un segno.</h2>
        <p class="lead">Ascoltiamo come vivete la casa e la disegniamo in 3D. Per chi acquista da noi il progetto è gratis.</p>
        {piu("servizi.html", "Come lavoriamo")}''', 'disegno-bagno.webp', 'Disegno a linee di un bagno', v0=1.12, v1=1.9, titolo='Il progetto')}
    {tappa(2, 3, 190, f'''<h2>Arredo bagno</h2>
        <p class="lead">Mobili, lavabi, specchiere, box doccia e vasche, fino agli accessori che completano la stanza.</p>
        {piu("arredo-bagno.html", "Vedi l’arredo bagno")}''', 'faccia-arredo.webp', 'Bagno con vasca freestanding', v0=2.2, v1=2.86, id_='prodotti', titolo='Arredo bagno')}
    {tappa(3, 4, 190, f'''<h2>Rivestimenti</h2>
        <p class="lead">Decori, effetti materici e pietre per bagni, cucine e pareti d’arredo.</p>
        {piu("pavimenti-rivestimenti.html#rivestimenti", "Vedi i rivestimenti")}''', 'faccia-rivestimenti.webp', 'Parete di bagno rivestita in marmo', v0=3.2, v1=3.86, titolo='Rivestimenti')}
    {tappa(4, 5, 190, f'''<h2>Pavimenti</h2>
        <p class="lead">Gres porcellanato, parquet e laminati, per gli interni e per gli esterni.</p>
        {piu("pavimenti-rivestimenti.html", "Vedi i pavimenti")}''', 'faccia-pavimenti.webp', 'Pavimento in legno posato a spina di pesce', v0=4.2, v1=4.86, titolo='Pavimenti')}
    {tappa(5, 6, 190, f'''<h2>Sanitari e rubinetteria</h2>
        <p class="lead">Vasi, bidet, miscelatori e colonne doccia fatti per durare.</p>
        {piu("sanitari-rubinetteria.html", "Vedi sanitari e rubinetti")}''', 'faccia-sanitari.webp', 'Lavabo e rubinetto su top in marmo', v0=5.2, v1=5.86, titolo='Sanitari e rubinetteria')}
    {tappa(6, 7, 260, f'''<h2>Portiamo tutto a casa vostra.</h2>
        <p class="lead">La consegna a domicilio è già compresa nel prezzo.</p>''', 'campioni.webp', 'Campioni di marmo e pietra', v0=6.24, v1=6.96, titolo='La consegna')}
    {tappa(7, 8, 260, f'''<h2>Ogni pezzo trova il suo posto.</h2>
        <p class="lead">Pavimento e pareti, proprio come li avete visti nel progetto.</p>''', 'marmo-bianco.webp', 'Lastra di marmo bianco', v0=7.2, v1=7.96, titolo='I materiali')}
    {tappa(8, 9, 230, f'''<h2>Poi la stanza prende vita.</h2>
        <p class="lead">Vasca, mobili, specchi e luci dei marchi che trattiamo, scelti per stare bene insieme.</p>''', 'bagno.webp', 'Bagno finito con parete blu e luci calde', v0=8.1, v1=8.84, titolo='L’arredo')}
    {tappa(9, 10, 400, f'''<h2>Fino all’ultima goccia.</h2>
        <p class="lead">Rubinetteria che dura nel tempo e consuma meno acqua.</p>''', 'bagno-marmo.webp', 'Lavabo con rubinetto', v0=9.1, v1=9.96, titolo='L’acqua')}
    {tappa(10, 11, 300, f'''<h2>Questa potrebbe essere la vostra.</h2>
        <p class="lead solo-3d">Toccate un abbinamento: le piastrelle si girano da sole.</p>
        <div class="campioni" role="group" aria-label="Combinazioni di materiali">{tasti}</div>
        <a class="btn" href="#preventivo" data-quote="Progetto e rendering 3D" data-porta-abbinamento>Partiamo da questa {ic("arrow")}</a>''', 'hero.webp', 'Bagno con rivestimenti in marmo', v0=10.42, v1=11.06, titolo='La casa finita')}
    <nav class="guida" aria-label="Capitoli del viaggio"><ol>{guida}</ol></nav>
  </div>

  <div class="epilogo">
  <section class="section marchi">
    <div class="wrap">
      <h2>I marchi che trattiamo.</h2>
      <p class="lead" data-reveal>Ceramiche, arredo bagno e rubinetteria di produttori affermati. Venite a toccarli con mano.</p>
      <a class="btn" href="contatti.html#appuntamento" data-reveal>Prenotate una visita {ic("arrow")}</a>
    </div>
    <div class="giostra">{anello(tutti[:12], 0)}{anello(tutti[12:], 1)}</div>
  </section>

''' + recensioni() + quote_form() + '</div>\n' + FOOTER)

def split(titolo, corpo, foto, rev=False, id_=''):
    return f'''<div class="split{" split--rev" if rev else ""}"{f' id="{id_}"' if id_ else ""}>
        <div class="prose"><h2>{titolo}</h2>
          {corpo}
        </div>
        {foto}
      </div>
      '''
def testo(t): return f'<p data-reveal>{t}</p>'
def elenco(v): return punti(v).replace('<ul ', '<ul data-reveal ')
def bottone(t, q): return f'<a class="btn" href="#preventivo" data-quote="{q}" data-reveal>{t} {ic("arrow")}</a>'
def sezione(*parti, stile=''):
    return f'''  <section class="section su-chiaro" data-tessere{stile}>
    <div class="wrap">
      {''.join(parti)}
    </div>
  </section>
'''
def marchi(titolo, lst):
    return sezione(f'<div class="head head--solo"><h2>{titolo}</h2></div><div data-reveal>{brands(lst)}</div>', stile=' style="background:var(--calacatta);padding-bottom:clamp(130px,16vw,230px)"')

def chi_siamo():
    return (head('Chi siamo — Euroceramiche Niscemi', 'Euroceramiche: showroom di arredo bagno, pavimenti, rivestimenti, sanitari e rubinetteria a Niscemi. Professionalità, esperienza e passione per la ceramica.')
            + header('chi-siamo.html')
            + page_head('Chi siamo', 'Esperienza e passione per la ceramica.', 'Uno showroom a Niscemi dove scegliere con calma, insieme a chi conosce davvero i materiali.',
                        'living-marmo.webp', 'Soggiorno con parete in grandi lastre effetto marmo', '40% 50%', 'cubo')
            + sezione(
                split('Un punto di riferimento per la casa.',
                      testo('Siamo specializzati in pavimenti e rivestimenti, arredo bagno, sanitari, rubinetteria e accessori. Nel tempo ci siamo guadagnati la fiducia di tante famiglie di Niscemi, Gela e dintorni, con materiali di prima scelta e un servizio attento.')
                      + testo('Lavoriamo con produttori affermati e seguiamo le novità del settore, per proporre soluzioni belle da vedere e fatte per durare.'),
                      esa('faccia-arredo.webp', 'Bagno con vasca freestanding e parete blu', 1600, 1600)),
                split('Ascoltare, proporre, mostrare.',
                      elenco(['Partiamo dal vostro spazio e dalle vostre abitudini, non dal catalogo.', 'Vi proponiamo poche soluzioni, ben ragionate, tra i marchi che trattiamo.', 'Vi mostriamo il risultato con un rendering 3D prima di decidere.', 'Consegniamo a domicilio e restiamo disponibili anche dopo.']),
                      esa('campioni.webp', 'Mani che confrontano campioni di marmo', 1400, 934, '58% 50%'), rev=True))
            + cta_band('Venite a trovarci.', 'Lo showroom è in Via Paolo VI, 27 a Niscemi, aperto dal lunedì al sabato.', 'contatti.html#appuntamento', 'Prenotate una visita') + quote_form() + FOOTER)

def arredo_bagno():
    return (head('Arredo bagno a Niscemi e Gela — Euroceramiche', 'Arredo bagno a Niscemi: mobili, lavabi, specchiere, box doccia, vasche, idromassaggio e accessori. Palombini, Royo, Blue Life, Vica, Eban e altri marchi.')
            + header('arredo-bagno.html')
            + page_head('Arredo bagno', 'Un bagno che vi somiglia.', 'Mobili, sanitari, docce e accessori dei marchi più apprezzati, scelti insieme a un consulente e pensati per il vostro spazio.',
                        'hero.webp', 'Bagno elegante con rivestimenti in marmo e vasca', '60% 50%', 'vasca')
            + sezione(
                split('Bello, pratico, su misura.',
                      testo('Qui trovate l’assortimento completo per il bagno. Teniamo conto di tutto: spazio disponibile, stile della casa, abitudini di chi lo usa, incontro tra vecchio e nuovo.')
                      + elenco(['Mobili lavabo e lavabi', 'Specchiere, anche con illuminazione integrata', 'Box doccia: cabine, piatti doccia e vetri su misura', 'Vasche da bagno e idromassaggio', 'Termoarredo e termoidraulica'])
                      + bottone('Preventivo per il bagno', 'Arredo bagno'),
                      esa('faccia-arredo.webp', 'Bagno con vasca freestanding e mobile sospeso', 1600, 1600)),
                split('I dettagli che fanno la differenza.',
                      testo('Portasciugamani, mensole, specchi, luci e complementi coordinati con finiture e rubinetteria, per un bagno curato in ogni parte.')
                      + bottone('Preventivo per gli accessori', 'Accessori'),
                      esa('pietra-beige.webp', 'Bagno con nicchie, accessori e luci', 900, 601, '66% 50%'), rev=True, id_='accessori'))
            + abbinamenti() + marchi('I marchi per il bagno.', BRANDS_BAGNO) + quote_form('Arredo bagno') + FOOTER)

def pavimenti():
    return (head('Pavimenti e rivestimenti a Niscemi e Gela — Euroceramiche', 'Pavimenti e rivestimenti a Niscemi: gres porcellanato, parquet e laminati, pietre naturali e ricostruite, ceramiche decorative. Imola, Dado Ceramica, Herberia, FAP.')
            + header('pavimenti-rivestimenti.html')
            + page_head('Pavimenti e rivestimenti', 'Superfici per ogni stanza.', 'Gres porcellanato, parquet e laminati, pietre naturali e ricostruite: per interni ed esterni, in tanti formati e finiture.',
                        'legno.webp', 'Soggiorno con pavimento in legno posato a spina di pesce', '30% 60%', 'piastrelle')
            + sezione(
                split('Gres porcellanato.',
                      testo('Resistente, impermeabile e facile da pulire, si adatta a qualunque stile. Lo trovate smaltato, lappato o levigato, per la casa e per gli spazi professionali.')
                      + bottone('Preventivo pavimenti', 'Pavimenti'),
                      esa('cemento.webp', 'Ambiente con pavimento in gres e parete effetto cemento', 900, 601, '40% 50%')),
                split('Parquet e laminati.',
                      testo('Il legno dà calore e carattere a ogni stanza. Proponiamo legno massello tradizionale e prefiniti multistrato, con uno strato superiore in legno nobile di spessore variabile.')
                      + bottone('Preventivo parquet', 'Pavimenti'),
                      esa('faccia-pavimenti.webp', 'Pavimento in legno a spina di pesce', 1600, 1600), rev=True),
                split('Pareti con personalità.',
                      testo('Ceramiche decorative, effetti materici, pietre naturali e ricostruite per bagni, cucine e pareti d’arredo, in tanti formati, colori e stili.')
                      + bottone('Preventivo rivestimenti', 'Rivestimenti'),
                      esa('pietra-lavica.webp', 'Parete rivestita in pietra scura con mensola', 900, 900), id_='rivestimenti'))
            + abbinamenti() + marchi('Ceramiche e superfici.', BRANDS_CER) + quote_form('Pavimenti') + FOOTER)

def sanitari():
    return (head('Sanitari e rubinetteria a Niscemi e Gela — Euroceramiche', 'Sanitari e rubinetteria a Niscemi: vasi, bidet, lavabi, miscelatori e colonne doccia. Carlo Frattini, Mamoli, Morini, Keller Taps, Gattoni, Paffoni e altri.')
            + header('sanitari-rubinetteria.html')
            + page_head('Sanitari e rubinetteria', 'Belli oggi, affidabili ogni giorno.', 'Sanitari e rubinetteria scelti per durare, funzionare bene ogni giorno e ridurre lo spreco d’acqua.',
                        'bagno.webp', 'Bagno con vasca, specchio illuminato e rubinetteria', '', 'rubinetto')
            + sezione(
                split('Bella da vedere, fatta per durare.',
                      testo('La rubinetteria incide sull’aspetto del bagno, sulla comodità di tutti i giorni e sui consumi. Per questo proponiamo solo prodotti realizzati con materiali e tecnologie affidabili.')
                      + elenco(['Miscelatori per lavabo, bidet e vasca', 'Colonne e soffioni doccia', 'Sistemi che riducono il consumo d’acqua'])
                      + bottone('Chiedete un preventivo', 'Sanitari e rubinetteria'),
                      esa('faccia-sanitari.webp', 'Lavabo d’appoggio e rubinetto su top in marmo', 1600, 1600)),
                split('Comfort e pulizia.',
                      testo('Vasi, bidet e lavabi in ceramica di qualità, sospesi o a terra, coordinati con mobili e accessori. Vi aiutiamo a scegliere forme e dimensioni giuste per il vostro bagno.'),
                      esa('faccia-rivestimenti.webp', 'Bagno con sanitari sospesi e mobile lavabo', 1600, 1600), rev=True))
            + marchi('Sanitari e rubinetteria, i marchi.', BRANDS_RUB) + quote_form('Sanitari e rubinetteria') + FOOTER)

def servizi():
    faq = [('Il preventivo è davvero gratuito?', 'Sì, gratuito e senza impegno. Potete chiederlo in showroom, per telefono o da questo sito.'),
           ('Quanto costa il rendering 3D?', 'Nulla per chi acquista i materiali da noi: progetto, rendering e preventivo sono compresi.'),
           ('La consegna si paga a parte?', 'No, la consegna a domicilio è già compresa nel prezzo finale.'),
           ('Serve un appuntamento?', 'No, siete i benvenuti negli orari di apertura. Per un progetto completo però conviene prenotare: avrete più tempo dedicato.')]
    return (head('Servizi — Rendering 3D, preventivi gratuiti e consegna — Euroceramiche Niscemi', 'Progettazione e rendering 3D gratuiti, preventivi gratuiti, consegna a domicilio inclusa, assistenza pre e post vendita. Showroom Euroceramiche a Niscemi.')
            + header('servizi.html')
            + page_head('Servizi', 'La casa che avete in mente, prima di costruirla.', 'Progettazione, rendering 3D e preventivi gratuiti, consegna inclusa e assistenza prima e dopo la vendita.',
                        'campioni.webp', 'Mani che confrontano campioni di materiali su un tavolo di progetto', '50% 40%', 'progetto')
            + sezione(SERVICES, stile=' style="padding-bottom:clamp(130px,16vw,230px)"') + cantiere(False)
            + sezione(
                split('Niente lasciato all’immaginazione.',
                      testo('Piantine e disegni spesso non bastano per capire come sarà davvero una stanza. Partendo dalle vostre misure creiamo modelli tridimensionali e immagini realistiche: spazi, arredi e finiture, come se ci foste dentro.')
                      + elenco(['Gratuito per chi acquista i materiali da noi', 'Basato sulle misure reali delle vostre stanze', 'Per chi lo desidera, collaborazione con un team di architetti'])
                      + bottone('Richiedete il vostro progetto', 'Progetto e rendering 3D'),
                      esa('living-marmo-900.webp', 'Soggiorno progettato con parete in lastre e mensole in legno', 900, 600, '46% 50%')),
                split('Un consulente tutto per voi.',
                      testo('Vi accogliamo in showroom e, se volete, fissiamo un appuntamento per dedicare al vostro progetto tutto il tempo che serve. Anche dopo l’acquisto sapete sempre a chi rivolgervi.'),
                      esa('cucina-900.webp', 'Cucina luminosa con isola e pavimento chiaro', 900, 603, '45% 50%'), rev=True))
            + sezione('<div class="head head--solo"><h2>Prima di chiedere.</h2></div><div class="faq" data-reveal>' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq) + '</div>',
                      stile=' style="background:var(--calacatta);padding-bottom:clamp(130px,16vw,230px)"')
            + quote_form('Progetto e rendering 3D') + FOOTER)

def contatti():
    days = [(1, 'Lunedì', '08:00-13:00,15:00-20:00', '8:00–13:00<br>15:00–20:00'), (2, 'Martedì', '08:00-13:00,15:00-20:00', '8:00–13:00<br>15:00–20:00'),
            (3, 'Mercoledì', '08:00-13:00,15:00-20:00', '8:00–13:00<br>15:00–20:00'), (4, 'Giovedì', '08:00-13:00,15:00-20:00', '8:00–13:00<br>15:00–20:00'),
            (5, 'Venerdì', '08:00-13:00,15:00-20:00', '8:00–13:00<br>15:00–20:00'), (6, 'Sabato', '08:30-13:00,15:00-20:00', '8:30–13:00<br>15:00–20:00'), (0, 'Domenica', '', 'Chiuso')]
    rows = ''.join(f'<tr data-day="{d}" data-hours="{h}"><th scope="row">{n}</th><td>{t}</td></tr>' for d, n, h, t in days)
    return (head('Contatti e orari — Euroceramiche, Via Paolo VI 27, Niscemi', 'Euroceramiche, Via Paolo VI 27, 93015 Niscemi (CL). Tel. 0933 953210, cell. 320 3513244, infoeuroceramiche@gmail.com. Orari e preventivo gratuito.', LOCAL_BUSINESS)
            + header('contatti.html')
            + page_head('Contatti', 'Parliamo della vostra casa.',
                        'Venite in showroom, chiamateci o scriveteci: più dettagli ci date sul progetto, più precisa sarà la nostra risposta.', scena='paese')
            + f'''  <section class="section su-chiaro" data-tessere>
    <div class="wrap contact">
      <div class="info" data-reveal>
        <span class="status" data-status><i></i><span>Orari showroom</span></span>
        <address>Euroceramiche<br>Via Paolo VI, 27<br>93015 Niscemi (CL)</address>
        <div class="channels">
          <a href="tel:+390933953210" data-tel="phone">{ic('phone')} +39 0933 953210</a>
          <a href="tel:+393203513244" data-tel="mobile">{ic('phone')} +39 320 351 3244</a>
          <a href="https://wa.me/393919113023" data-wa="Buongiorno, vorrei qualche informazione." target="_blank" rel="noopener">{ic('wa')} Scrivici su WhatsApp</a>
          <a href="mailto:infoeuroceramiche@gmail.com" data-mail>{ic('mail')} infoeuroceramiche@gmail.com</a>
          {''.join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}: {t}">{ic(i)} {t}</a>' for i, n, u, t in SOCIAL)}
        </div>
        <dl class="dati">
          <div><dt>Ragione sociale</dt><dd>Euroceramiche di Di Giovanni Donatella</dd></div>
          <div><dt>Sede</dt><dd>Via Paolo VI, 27, 93015 Niscemi (CL)</dd></div>
          <div><dt>Partita IVA</dt><dd>01619090853</dd></div>
        </dl>
      </div>
      <div class="orari" data-reveal style="--i:1">
        <h2>Orari di apertura</h2>
        <!-- Orari: unica fonte di verità per lo stato "aperto ora". Formato: HH:MM-HH:MM separati da virgola. -->
        <table class="hours" aria-label="Orari di apertura">{rows}</table>
        <a class="btn" href="https://www.google.com/maps/dir/?api=1&destination=Euroceramiche%2C+Via+Paolo+VI+27%2C+93015+Niscemi+CL&destination_place_id=ChIJN63tCegGERMRN8OJNcPewUs" data-maps target="_blank" rel="noopener">{ic('pin')} Indicazioni stradali</a>
      </div>
    </div>
  </section>
''' + appuntamento() + recensioni(chiaro=True) + quote_form() + FOOTER)

def privacy():
    return (head('Privacy e cookie — Euroceramiche', 'Informativa privacy e cookie di Euroceramiche, Niscemi.')
            + header('')
            + page_head('Privacy e cookie', 'Informativa privacy.', 'Modello da far verificare a un consulente prima della pubblicazione.')
            + '''  <section class="section su-chiaro" data-tessere>
    <div class="wrap prose legale" style="max-width:760px">
      <h2>Titolare del trattamento</h2>
      <p>Euroceramiche di Di Giovanni Donatella, Via Paolo VI, 27 — 93015 Niscemi (CL), P.IVA 01619090853. Email: infoeuroceramiche@gmail.com · Tel. +39 0933 953210.</p>
      <h2>Quali dati e perché</h2>
      <p>Solo i dati che ci inviate voi tramite il modulo, WhatsApp, telefono o email (nome, telefono, comune, informazioni sul progetto), usati esclusivamente per rispondere alla richiesta e preparare il preventivo (art. 6.1.b GDPR).</p>
      <h2>Appuntamenti</h2>
      <p>Per fissare una visita usiamo nome, telefono, giorno, ora e le note che scrivete, solo per organizzare l'incontro (art. 6.1.b GDPR).</p>
      <h2>Recensioni</h2>
      <p>Se ci inviate una recensione e date il consenso, pubblichiamo sul sito testo, voto, nome e comune (art. 6.1.a GDPR). Potete chiederci di toglierla in qualsiasi momento. Il pulsante per Google porta fuori dal sito: lì vale l'informativa di Google.</p>
      <h2>Come vengono trasmessi</h2>
      <p>I moduli non salvano dati sul sito: aprono WhatsApp o il vostro programma di posta con il messaggio già scritto, che decidete voi se inviare. WhatsApp è un servizio di WhatsApp Ireland Ltd., con una propria informativa.</p>
      <h2>Cookie</h2>
      <p>Il sito non usa cookie di profilazione né servizi di terze parti: caratteri e immagini sono ospitati sul sito stesso. Per questo non serve un banner cookie.</p>
      <h2>I vostri diritti</h2>
      <p>Potete chiedere accesso, rettifica o cancellazione dei dati scrivendo a infoeuroceramiche@gmail.com, e proporre reclamo al Garante per la protezione dei dati personali.</p>
    </div>
  </section>
''' + FOOTER)

PAGES = {'index.html': home, 'chi-siamo.html': chi_siamo, 'arredo-bagno.html': arredo_bagno,
         'pavimenti-rivestimenti.html': pavimenti, 'sanitari-rubinetteria.html': sanitari,
         'servizi.html': servizi, 'contatti.html': contatti, 'privacy.html': privacy}

if __name__ == '__main__':
    for name, fn in PAGES.items():
        html = fn()
        if 'data-scena' not in html and 'class="viaggio"' not in html:   # niente 3D dove non serve
            html = ''.join(l for l in html.splitlines(True) if 'assets/js/viaggio.js' not in l)
        html = re.sub(r'href="([a-z-]+\.html)(#[a-z-]+)"', r'href="\1\2" data-pagina="\1"', html)   # serve solo all'anteprima, vedi site.js
        (ROOT / name).write_text(html, encoding='utf-8')
        print('scritto', name)
