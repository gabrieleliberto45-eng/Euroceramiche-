/* Euroceramiche — comportamento della pagina. Nessuna libreria esterna, nessun cookie. */
{
/* ------------------------------------------------------------------
   DATI DA COMPLETARE: quello che resta vuoto non compare nel sito.
   whatsapp: solo cifre con prefisso, es. '393331234567'
   ------------------------------------------------------------------ */
const NEGOZIO = {
  indirizzo: '',
  citta: '93015 Niscemi (CL), Sicilia',
  telefono: '',
  whatsapp: '',
  email: 'info@euroceramiche-niscemi.it',
  orari: ''
};

/* Lastre: nome, finitura, colori di fondo e abbinamenti consigliati */
const LASTRE = [
  { id: 'onix', nome: 'Onix Gold', fin: 'Effetto onice, lucido', fondo: '#eae3d9', tono: 'chiaro', testo: 'Avorio con vene dorate. Porta luce anche dove ce n\'è poca e non stanca mai.', stanza: 'Cucina con isola rivestita in Onix Gold',
    abb: [['Bianco calce', '#f7f3ec'], ['Rovere naturale', '#b07b46'], ['Ottone satinato', '#b8923f'], ['Terracotta', '#c0673f']] },
  { id: 'miele', nome: 'V Miele', fin: 'Effetto legno a spina, opaco', fondo: '#c6a988', tono: 'chiaro', testo: 'La spina francese in gres: il calore del legno, senza temere l\'acqua.', stanza: 'Soggiorno di uno chalet con camino e pavimento V Miele',
    abb: [['Bianco latte', '#efe8dc'], ['Pietra scura', '#4a4039'], ['Ferro nero', '#1d1b19'], ['Ruggine', '#96441f']] },
  { id: 'verde', nome: 'Diamond Smeraldo', fin: 'Effetto pietra preziosa, lucido', fondo: '#38412f', tono: 'scuro', testo: 'Un verde vivo, da accostare a pareti chiare e a un solo tessuto importante.', stanza: 'Sala da pranzo con poltroncine in velluto e pavimento Diamond Smeraldo',
    abb: [['Bianco salvia', '#e6e6da'], ['Marmo bianco', '#d9d6cf'], ['Ottone lucido', '#c69a4c'], ['Velluto smeraldo', '#0f5a3c']] },
  { id: 'nero', nome: 'Black Gold', fin: 'Effetto marmo, lucido', fondo: '#1b1714', tono: 'scuro', testo: 'Nero profondo, vene di rame e oro. Vuole poche cose intorno, scelte bene.', stanza: 'Salone con camino e pavimento Black Gold',
    abb: [['Tortora caldo', '#8d7c69'], ['Noce', '#6b4630'], ['Oro spazzolato', '#c39a55'], ['Bianco lana', '#e9e2d6']] },
  { id: 'blu', nome: 'Diamond Dark Blue', fin: 'Effetto pietra preziosa, lucido', fondo: '#1d2440', tono: 'scuro', testo: 'Il blu del mare di notte. In bagno, anche a parete, diventa un quadro.', stanza: 'Bagno con vasca e pavimento Diamond Dark Blue',
    abb: [['Cemento grafite', '#4a4a4b'], ['Noce canaletto', '#6b4024'], ['Ottone', '#b8893f'], ['Lino chiaro', '#dcd5c9']] }
];

const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
const lim = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const fra = (x, a, b) => lim((x - a) / (b - a));
const dolce = x => x * x * (3 - 2 * x);

/* --- costruzione --- */
$('.stanze').innerHTML = LASTRE.map((l, i) => `<img src="img/${l.id}.webp" width="1200" height="1500" alt="${l.stanza}, render 3D" ${i ? 'loading="lazy"' : ''}>`).join('');
$('.lastra').innerHTML = LASTRE.map(l => `<div style="--t:url(../img/lastra-${l.id}.webp);--lucido:${l.fin.includes('opaco') ? 0 : 1}"><s></s><u></u><b style="background-image:url(img/lastra-${l.id}.webp)"></b></div>`).join('');
$('.nomi').innerHTML = LASTRE.map(l => `<article><h3>${l.nome}</h3><small>${l.fin}. Gres 60×120 cm, 10 mm, rettificato</small><p>${l.testo}</p><ul class="campioni" style="list-style:none;padding:0" aria-label="Colori da abbinare">${l.abb.map(([n, c], k) => `<li style="--n:${k}"><i style="--c:${c}"></i>${n}</li>`).join('')}</ul></article>`).join('');
$('.scelta').innerHTML = LASTRE.map((l, i) => `<button type="button" data-i="${i}" aria-pressed="false" aria-label="${l.nome}" style="background-image:url(img/lastra-${l.id}.webp)"></button>`).join('');

const manifesto = $('.parole');
manifesto.innerHTML = manifesto.textContent.trim().split(/\s+/).map(p => `<span>${p}</span>`).join(' ');
const parole = $$('span', manifesto);

$$('.menu a').forEach((a, i) => a.style.setProperty('--n', i));
$$('.strati li').forEach((a, i) => a.style.setProperty('--n', i));
$('#anno').textContent = new Date().getFullYear();

/* Il salone si compone: lastre 60×120 che girano e lasciano vedere la stanza */
const posa = $('.posa');
if (!calmo) {
  const w = innerWidth, h = innerHeight, col = w < 700 ? 4 : Math.round(w / 190), lato = w / col, righe = Math.ceil(h / (lato * 2));
  posa.style.gridTemplate = `repeat(${righe},1fr)/repeat(${col},1fr)`;
  for (let r = 0; r < righe; r++) for (let c = 0; c < col; c++) {
    const i = document.createElement('i');
    i.style.setProperty('--d', (.25 + (c / col) * .55 + (righe - 1 - r) * .12).toFixed(2));
    if ((r + c) % 2) i.style.backgroundPosition = '50% 100%';
    posa.append(i);
  }
  setTimeout(() => posa.remove(), 3200);
}

/* --- scene --- */
const scene = $$('.scena').map(el => ({ el, fermo: $('.fermo', el) }));
const S = n => scene.find(s => s.el.classList.contains(n));
const hero = $('.hero'), servizi = $('.servizi ol'), contatti = $('.contatti');

/* Villa: fotogrammi disegnati su canvas in base allo scroll */
const N = 85, film = $('#film'), cf = film.getContext('2d'), alone = $('.alone').getContext('2d');
const piccolo = innerWidth < 861 && devicePixelRatio * innerWidth < 1300;
const quadri = Array(N); let ultimo = -1, avviato = false;
if (piccolo) { film.width = 450; film.height = 800; }
const carica = i => new Promise(ok => { const m = new Image(); m.onload = () => { quadri[i] = m; ok(); mostra(voluto, true); }; m.onerror = ok; m.src = `villa/${piccolo ? 'm' : ''}${String(i).padStart(2, '0')}.webp`; });
let voluto = 0;
const mostra = (i, forza) => {
  voluto = i; let k = i;
  for (let d = 0; d < N; d++) { if (quadri[i - d]) { k = i - d; break; } if (quadri[i + d]) { k = i + d; break; } }
  if (!quadri[k] || (k === ultimo && !forza) || (k === ultimo && forza)) return;
  ultimo = k; cf.drawImage(quadri[k], 0, 0, film.width, film.height); alone.drawImage(quadri[k], 0, 0, 18, 32);
};
const avvia = async () => {
  if (avviato) return; avviato = true;
  const ordine = []; for (const passo of [12, 6, 3, 1]) for (let i = 0; i < N; i += passo) if (!ordine.includes(i)) ordine.push(i);
  let j = 0; await Promise.all(Array.from({ length: 6 }, async () => { while (j < ordine.length) await carica(ordine[j++]); }));
};
new IntersectionObserver((e, o) => { if (e[0].isIntersecting) { avvia(); o.disconnect(); } }, { rootMargin: '200% 0px' }).observe($('.villa'));
const battute = $$('.battute>*');

/* Lastre */
let attiva = -1;
const gruppi = [$$('.stanze img'), $$('.lastra>div'), $$('.nomi article')], tasti = $$('.scelta button');
const scegli = i => {
  if (i === attiva) return;
  gruppi.forEach(g => g.forEach((e, k) => { e.classList.toggle('on', k === i); e.classList.toggle('prima', k === attiva); }));
  tasti.forEach((b, k) => b.setAttribute('aria-pressed', k === i));
  const l = LASTRE[i], s = S('lastre').el; s.dataset.fondo = l.fondo; s.dataset.tono = l.tono; attiva = i;
};
$$('.stanze img').forEach(m => { const io = new IntersectionObserver(e => { if (e[0].isIntersecting) { m.loading = 'eager'; io.disconnect(); } }, { rootMargin: '150% 0px' }); io.observe($('.lastre')); });
tasti.forEach(b => b.addEventListener('click', () => {
  const s = S('lastre').el, i = +b.dataset.i;
  if (calmo) { scegli(i); tinta(); return; }
  scrollTo({ top: s.getBoundingClientRect().top + scrollY + (s.offsetHeight - innerHeight) * (i + .5) / LASTRE.length, behavior: 'smooth' });
}));
if (matchMedia('(hover:hover)').matches && !calmo) $('.lastre').addEventListener('pointermove', e => {
  const l = $('.lastra').style; l.setProperty('--mx', (e.clientX / innerWidth - .5).toFixed(3)); l.setProperty('--my', (e.clientY / innerHeight - .5).toFixed(3));
});

/* Fondo della pagina: prende il colore della sezione al centro dello schermo */
const sezioni = $$('[data-fondo]'), testata = $('.testata'), tema = $('meta[name=theme-color]');
const voci = $$('.menu a:not(.bottone)');
let tintaOra = '';
const tinta = () => {
  const m = innerHeight * .5, s = sezioni.find(x => { const r = x.getBoundingClientRect(); return r.top <= m && r.bottom > m; }) || sezioni[0];
  if (s.dataset.fondo + s.id === tintaOra) return; tintaOra = s.dataset.fondo + s.id;
  document.body.style.setProperty('--fondo', s.dataset.fondo); document.body.classList.toggle('scuro', s.dataset.tono === 'scuro'); tema.content = s.dataset.fondo;
  voci.forEach(a => a.getAttribute('href') === '#' + s.id ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
};

let yPrima = scrollY;
const passo = () => {
  const vh = innerHeight, y = scrollY;
  testata.classList.toggle('staccata', y > 40);
  if (Math.abs(y - yPrima) > 6) { testata.classList.toggle('via', y > yPrima && y > vh * .6 && !document.documentElement.classList.contains('menu-aperto')); yPrima = y; }
  if (calmo) { tinta(); return; }
  hero.style.setProperty('--p', lim(y / vh).toFixed(4));
  const mr = manifesto.getBoundingClientRect(), mp = fra(vh * .82 - mr.top, 0, mr.height + vh * .3);
  parole.forEach((s, i) => s.classList.toggle('on', i < mp * parole.length));
  for (const s of scene) {
    const r = s.el.getBoundingClientRect(); if (r.bottom < -vh || r.top > vh * 1.5) continue;
    const p = lim(-r.top / (r.height - vh)); s.fermo.style.setProperty('--p', p.toFixed(4));
    if (s === S('villa')) { mostra(Math.round(fra(p, .02, .93) * (N - 1))); battute.forEach(b => b.classList.toggle('on', p >= +b.dataset.da && p < +b.dataset.a)); }
    else if (s === S('lastre')) { const q = p * LASTRE.length, i = Math.min(LASTRE.length - 1, Math.floor(q)); scegli(i); s.fermo.style.setProperty('--q', lim(q - i).toFixed(3)); }
    else if (s === S('progetto')) s.fermo.style.setProperty('--w', dolce(fra(p, .12, .8)).toFixed(4));
    else if (s === S('strati')) { s.fermo.style.setProperty('--o', dolce(fra(p, .06, .7)).toFixed(4)); s.fermo.classList.toggle('aperti', p > .12); }
  }
  let r = servizi.getBoundingClientRect(); servizi.style.setProperty('--p', fra(vh * .8 - r.top, 0, Math.max(r.height, vh * .35)).toFixed(3));
  r = contatti.getBoundingClientRect(); contatti.style.setProperty('--p', fra(vh - r.top, 0, r.height + vh).toFixed(3));
  tinta();
};
let atteso = false;
const chiedi = () => { if (!atteso) { atteso = true; requestAnimationFrame(() => { atteso = false; passo(); }); } };
addEventListener('scroll', chiedi, { passive: true }); addEventListener('resize', chiedi);

if (calmo) { /* movimento ridotto: ogni scena è ferma nel suo stato finale */
  scene.forEach(s => { s.el.style.height = 'auto'; s.fermo.style.position = 'relative'; });
  S('strati').fermo.style.setProperty('--o', 1); S('progetto').fermo.style.setProperty('--w', .5); parole.forEach(s => s.classList.add('on'));
  battute.at(-1).classList.add('on'); voluto = N - 1; carica(N - 1);
}
scegli(0); passo();

/* Dissolvenze */
const vede = new IntersectionObserver(es => es.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visto'); vede.unobserve(e.target); } }), { rootMargin: '0px 0px -10% 0px' });
const appare = (sel, cls = 'appare') => $$(sel).forEach((e, i) => { e.classList.add(cls); e.style.setProperty('--n', [...e.parentNode.children].indexOf(e) % 6); vede.observe(e); });
appare('.ambienti-testa>*,.servizi>h2,.servizi li,.calcolo>*,#modulo>*:not([hidden]),.domande>h2,.domande details,.contatti h2,.firma'); appare('.nastro figure', 'svela');

/* Menu */
const apri = $('.apri'), radice = document.documentElement;
const menu = si => { radice.classList.toggle('menu-aperto', si); apri.setAttribute('aria-expanded', si); apri.setAttribute('aria-label', si ? 'Chiudi il menu' : 'Apri il menu'); };
apri.addEventListener('click', () => menu(!radice.classList.contains('menu-aperto')));
$('#menu').addEventListener('click', e => e.target.closest('a') && menu(false));
addEventListener('keydown', e => { if (e.key === 'Escape' && radice.classList.contains('menu-aperto')) { menu(false); apri.focus(); } });
matchMedia('(min-width:861px)').addEventListener('change', () => menu(false));

/* Nastro degli ambienti */
const nastro = $('.nastro');
const vai = d => nastro.scrollBy({ left: d * ($('figure', nastro).offsetWidth + 20), behavior: calmo ? 'auto' : 'smooth' });
$$('[data-vai]').forEach(b => b.addEventListener('click', () => vai(+b.dataset.vai)));
nastro.addEventListener('keydown', e => { const d = { ArrowRight: 1, ArrowLeft: -1 }[e.key]; if (d) { e.preventDefault(); vai(d); } });

/* Calcolatore: lastra 0,60 × 1,20 m = 0,72 m² */
const mq = $('#mq'), pianta = $('#pianta'), pezzi = $('#pezzi'), TINTE = ['#b1b4ab', '#a1a498', '#8d9282', '#c4c7c1', '#a9ad9f'];
const conta = () => {
  const m = parseFloat(String(mq.value).replace(',', '.')), diag = $('#posa-x').checked, sf = diag ? 15 : 10;
  $('#scarto').textContent = `sfrido del ${sf}% compreso`;
  if (!(m > 0)) { pezzi.textContent = '0'; pianta.innerHTML = ''; return; }
  pezzi.textContent = Math.ceil(m * (1 + sf / 100) / .72 - 1e-9).toLocaleString('it-IT');
  const v = Math.min(m, 160), H = Math.sqrt(v / 1.5), W = H * 1.5, R = diag ? Math.hypot(W, H) / 2 : 0, x0 = diag ? W / 2 - R : 0, x1 = diag ? W / 2 + R : W, y0 = diag ? H / 2 - R : 0, y1 = diag ? H / 2 + R : H;
  let s = '', n = 0;
  for (let i = 0, x = x0; x < x1; x += .6, i++) for (let y = y0 - (i % 2) * .6; y < y1; y += 1.2) s += `<rect x="${x.toFixed(2)}" y="${y.toFixed(2)}" width=".585" height="1.185" fill="${TINTE[(n * 7 + i * 3) % 5]}" style="--n:${Math.round((x - x0) / (x1 - x0) * 500 + (y - y0) / (y1 - y0) * 260)}"/>`, n++;
  pianta.setAttribute('viewBox', `0 0 ${W.toFixed(2)} ${H.toFixed(2)}`); pianta.innerHTML = `<g ${diag ? `transform="rotate(45 ${W / 2} ${H / 2})"` : ''}>${s}</g>`;
};
let attesa; mq.addEventListener('input', () => { clearTimeout(attesa); attesa = setTimeout(conta, 180); });
$$('[name=posa]').forEach(r => r.addEventListener('change', conta)); conta();

/* Richiesta: prepara il testo e lo apre in WhatsApp (se configurato) o nella posta. Non dichiara mai "inviato". */
const modulo = $('#modulo'), errore = $('.errore'), pronta = $('.pronta');
modulo.addEventListener('submit', e => {
  e.preventDefault(); let primo;
  $$('[required]', modulo).forEach(c => { const no = c.type === 'checkbox' ? !c.checked : !c.value.trim(); c.setAttribute('aria-invalid', no); if (no && !primo) primo = c; });
  errore.hidden = !primo; if (primo) { errore.textContent = primo.id === 'privacy' ? 'Serve il consenso per potervi ricontattare.' : 'Compilate nome e recapito, così sappiamo chi richiamare.'; primo.focus(); return; }
  const d = new FormData(modulo), testo = [`Buongiorno, sono ${d.get('nome').trim()}.`, `Vorrei un preventivo per: ${d.get('interesse')}.`, mq.value ? `Superficie: ${mq.value} m² (circa ${pezzi.textContent} lastre 60×120).` : '', `Recapito: ${d.get('recapito').trim()}`, d.get('note').trim()].filter(Boolean).join('\n');
  const wa = NEGOZIO.whatsapp, url = wa ? `https://wa.me/${wa}?text=${encodeURIComponent(testo)}` : `mailto:${NEGOZIO.email}?subject=${encodeURIComponent('Richiesta di preventivo')}&body=${encodeURIComponent(testo)}`;
  $('p', pronta).textContent = wa ? 'La richiesta è pronta: apritela in WhatsApp e premete invia.' : `La richiesta è pronta: apritela nella posta e premete invia, oppure copiatela e scriveteci a ${NEGOZIO.email}.`;
  $('pre', pronta).textContent = testo; const a = $('a', pronta); a.href = url; a.textContent = wa ? 'Apri WhatsApp' : 'Apri la posta'; if (wa) { a.target = '_blank'; a.rel = 'noopener'; }
  pronta.hidden = false; pronta.focus({ preventScroll: true }); pronta.scrollIntoView({ block: 'nearest', behavior: calmo ? 'auto' : 'smooth' });
});
modulo.addEventListener('input', e => { e.target.removeAttribute('aria-invalid'); errore.hidden = true; });
$('button', pronta).addEventListener('click', async e => { const b = e.currentTarget; try { await navigator.clipboard.writeText($('pre', pronta).textContent); b.textContent = 'Copiato'; } catch { b.textContent = 'Selezionate il testo qui sopra'; } setTimeout(() => b.textContent = 'Copia il testo', 2500); });

/* Recapiti */
const riga = (t, v, h) => { if (!v) return; const d = document.createElement('div'), dt = document.createElement('dt'), dd = document.createElement('dd'); dt.textContent = t; if (h) { const a = document.createElement('a'); a.href = h; a.textContent = v; dd.append(a); } else dd.textContent = v; d.append(dt, dd); $('#recapiti').append(d); };
riga('Showroom', [NEGOZIO.indirizzo, NEGOZIO.citta].filter(Boolean).join(', '), `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent('Euroceramiche ' + (NEGOZIO.indirizzo || 'Niscemi'))}`);
riga('Telefono', NEGOZIO.telefono, 'tel:' + NEGOZIO.telefono.replace(/\s/g, '')); riga('WhatsApp', NEGOZIO.whatsapp && 'Scriveteci', 'https://wa.me/' + NEGOZIO.whatsapp); riga('Email', NEGOZIO.email, 'mailto:' + NEGOZIO.email); riga('Orari', NEGOZIO.orari);
}
