/* ==========================================================================
   Euroceramiche — script comune
   CONFIG: l'unico punto da modificare con i dati del negozio.
   ========================================================================== */
const CONFIG = {
  whatsapp: '393203513244',              // cellulare usato per WhatsApp (verificare)
  phone: '+39 0933 953210',
  mobile: '+39 320 351 3244',
  email: 'infoeuroceramiche@gmail.com',
  mapsQuery: 'Euroceramiche, Via Paolo VI 23, 93015 Niscemi CL',
  formEndpoint: ''                       // opzionale: URL Formspree/Netlify per ricevere anche i dati via POST
};

(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const reduce = !document.documentElement.classList.contains('fx');   // movimento ridotto, o telefono in orizzontale: pagina ferma
  const wa = text => `https://wa.me/${CONFIG.whatsapp}${text ? '?text=' + encodeURIComponent(text) : ''}`;

  /* Link da CONFIG */
  $$('[data-wa]').forEach(a => a.href = wa(a.dataset.wa));
  $$('[data-tel="phone"]').forEach(a => a.href = 'tel:' + CONFIG.phone.replace(/\s/g, ''));
  $$('[data-tel="mobile"]').forEach(a => a.href = 'tel:' + CONFIG.mobile.replace(/\s/g, ''));
  $$('[data-mail]').forEach(a => a.href = 'mailto:' + CONFIG.email);
  $$('[data-maps]').forEach(a => a.href = 'https://www.google.com/maps/dir/?api=1&destination=' + encodeURIComponent(CONFIG.mapsQuery));
  $$('[data-year]').forEach(el => el.textContent = new Date().getFullYear());

  /* Header e menu */
  const root = document.documentElement;
  const header = $('.header'), nav = $('#nav'), btn = $('.menu-btn');
  const setMenu = open => {
    nav.classList.toggle('is-open', open);
    header.classList.toggle('is-menu', open);
    btn.setAttribute('aria-expanded', open);
    btn.setAttribute('aria-label', open ? 'Chiudi il menu' : 'Apri il menu');
    document.body.style.overflow = open ? 'hidden' : '';
  };
  $$('a', nav).forEach((a, n) => a.style.setProperty('--n', n));
  btn?.addEventListener('click', () => setMenu(!nav.classList.contains('is-open')));
  nav?.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });
  addEventListener('keydown', e => { if (e.key === 'Escape' && nav?.classList.contains('is-open')) { setMenu(false); btn.focus(); } });
  matchMedia('(min-width: 1181px)').addEventListener('change', () => setMenu(false));

  /* Orari: aperto/chiuso sull'ora italiana */
  const rows = $$('.hours tr[data-day]');
  if (rows.length) {
    const DAYS = ['domenica', 'lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato'];
    const toMin = t => { const [h, m] = t.split(':').map(Number); return h * 60 + m; };
    const fmt = m => `${Math.floor(m / 60)}:${String(m % 60).padStart(2, '0')}`;
    const sched = {};
    rows.forEach(r => sched[r.dataset.day] = r.dataset.hours ? r.dataset.hours.split(',').map(x => x.split('-').map(toMin)) : []);
    const update = () => {
      const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Rome', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).map(x => [x.type, x.value]));
      const day = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(p.weekday), min = +p.hour * 60 + +p.minute;
      const today = sched[day] || [], slot = today.find(([a, b]) => min >= a && min < b);
      let text;
      if (slot) text = `Aperto ora · chiude alle ${fmt(slot[1])}`;
      else {
        const later = today.find(([a]) => a > min);
        if (later) text = `Chiuso · riapre alle ${fmt(later[0])}`;
        else for (let k = 1; k <= 7; k++) { const d = (day + k) % 7; if (sched[d]?.length) { text = `Chiuso · riapre ${k === 1 ? 'domani' : DAYS[d]} alle ${fmt(sched[d][0][0])}`; break; } }
      }
      $$('[data-status]').forEach(el => { el.dataset.open = !!slot; $('span', el).textContent = text; });
      rows.forEach(r => r.classList.toggle('is-today', +r.dataset.day === day));
    };
    update(); setInterval(update, 60000);
  } else {
    // pagine senza tabella: stato calcolato con gli orari standard del negozio
    const std = { 1: [[480, 780], [900, 1200]], 2: [[480, 780], [900, 1200]], 3: [[480, 780], [900, 1200]], 4: [[480, 780], [900, 1200]], 5: [[480, 780], [900, 1200]], 6: [[480, 780], [900, 1140]], 0: [] };
    const p = Object.fromEntries(new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Rome', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23' }).formatToParts(new Date()).map(x => [x.type, x.value]));
    const day = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(p.weekday), min = +p.hour * 60 + +p.minute;
    const open = (std[day] || []).some(([a, b]) => min >= a && min < b);
    $$('[data-status]').forEach(el => { el.dataset.open = open; $('span', el).textContent = open ? 'Showroom aperto ora' : 'Showroom chiuso ora'; });
  }


  /* ==========================================================================
     Grafica: tutto nasce dal cubo del marchio (esagono con tre facce)
     ========================================================================== */
  const NOTTE = '#0c211c', TONI = [[31, 74, 63], [20, 54, 46], [15, 41, 35]];
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const seg = (p, a, b) => clamp((p - a) / (b - a));
  const mix = (a, b, t) => a + (b - a) * t;
  const inOut = t => t < .5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2;
  const smooth = t => t * t * (3 - 2 * t);
  const caso = (a, b) => { const v = Math.sin(a * 127.1 + b * 311.7) * 43758.5453; return v - Math.floor(v); };
  const css = (el, k, v) => el.style.setProperty(k, v);
  const small = () => innerWidth <= 860;

  // canvas grande quanto il suo contenitore; restituisce il contesto già scalato
  const fit = (c, max = 2) => {
    const r = Math.min(devicePixelRatio || 1, max), w = c.clientWidth, h = c.clientHeight;
    const W = Math.round(w * r), H = Math.round(h * r);
    if (c.width !== W || c.height !== H) { c.width = W; c.height = H; }
    const x = c.getContext('2d'); x.setTransform(r, 0, 0, r, 0, 0);
    return { x, w, h };
  };
  // reticolo di esagoni che copre w × h
  const reticolo = (w, h, R) => {
    const dx = Math.sqrt(3) * R, dy = 1.5 * R, out = [];
    for (let r = 0; r * dy < h + R * 2; r++) for (let c = -1; c * dx < w + dx; c++) out.push({ x: c * dx + (r % 2 ? dx / 2 : 0), y: r * dy, r, c });
    return out;
  };
  const S3 = Math.sqrt(3) / 2;
  const esagono = (x, cx, cy, r) => {
    x.moveTo(cx, cy - r); x.lineTo(cx + S3 * r, cy - r / 2); x.lineTo(cx + S3 * r, cy + r / 2);
    x.lineTo(cx, cy + r); x.lineTo(cx - S3 * r, cy + r / 2); x.lineTo(cx - S3 * r, cy - r / 2); x.closePath();
  };
  // come object-fit: cover
  const cover = (x, im, w, h, fx = .5, fy = .5) => {
    const s = Math.max(w / im.naturalWidth, h / im.naturalHeight), W = im.naturalWidth * s, H = im.naturalHeight * s;
    x.drawImage(im, (w - W) * fx, (h - H) * fy, W, H);
  };
  const pronta = im => { im.loading = 'eager'; return im.decode ? im.decode().catch(() => {}) : Promise.resolve(); };
  const anima = (ms, passo, fine) => {
    let t0; const f = t => { t0 ??= t; const p = clamp((t - t0) / ms); passo(p); p < 1 ? requestAnimationFrame(f) : fine?.(); };
    requestAnimationFrame(f);
  };

  /* Dissolvenza a tessere: una copertura piena si scompone in cubi che si ritirano */
  const dissolvi = (c, { colore = NOTTE, ms = 1300, cx = .5, cy = .5, cubi = false, fine } = {}) => {
    const { x, w, h } = fit(c, 1.5), R = Math.max(26, Math.max(w, h) / 13), far = Math.hypot(Math.max(cx, 1 - cx) * w, Math.max(cy, 1 - cy) * h);
    const celle = reticolo(w, h, R).map(e => ({ ...e, d: clamp(Math.hypot(e.x - cx * w, e.y - cy * h) / far * .85 + caso(e.r, e.c) * .15) }));
    const base = [12, 33, 28];
    const disegna = p => {
      x.clearRect(0, 0, w, h);
      if (p <= 0) { x.fillStyle = colore; x.fillRect(0, 0, w, h); return; }
      if (!cubi) x.beginPath();
      for (const e of celle) {
        const t = clamp((p * 1.6 - e.d) / .6), r = R * 1.03 * (1 - inOut(t));
        if (r < .4) continue;
        if (!cubi) { esagono(x, e.x, e.y, r); continue; }
        const k = clamp(p * 1.6 * 2.4 - e.d), a = S3 * r;       // le tre facce prendono luce prima di ritirarsi
        [[0, -r, a, -r / 2, 0, 0, -a, -r / 2], [-a, -r / 2, 0, 0, 0, r, -a, r / 2], [a, -r / 2, 0, 0, 0, r, a, r / 2]].forEach((q, f) => {
          x.beginPath(); x.moveTo(e.x + q[0], e.y + q[1]); x.lineTo(e.x + q[2], e.y + q[3]); x.lineTo(e.x + q[4], e.y + q[5]); x.lineTo(e.x + q[6], e.y + q[7]); x.closePath();
          x.fillStyle = x.strokeStyle = `rgb(${base.map((b, i) => Math.round(mix(b, TONI[f][i], k))).join()})`; x.fill(); if (t === 0) x.stroke();
        });
      }
      if (!cubi) { x.fillStyle = colore; x.fill(); }
    };
    disegna(0);
    return () => anima(ms, disegna, fine);
  };

  /* Scene legate allo scroll: avanzamento da 0 a 1, ammorbidito, calcolato solo quando la scena è vicina */
  const scene = [];
  const scena = (el, misura, passo) => { if (el) scene.push({ el, misura, passo, cur: null, top: 0, h: 0 }); };
  const percorso = s => (scrollY - s.top) / Math.max(1, s.h - innerHeight);                    // sezioni bloccate
  const passaggio = s => (scrollY + innerHeight - s.top) / (s.h + innerHeight);                 // elementi che attraversano lo schermo
  let giro = 0, ultimo = 0;
  const misura = () => { scene.forEach(s => { const r = s.el.getBoundingClientRect(); s.top = r.top + scrollY; s.h = r.height; s.cur = s.cur === null ? null : s.cur; }); sveglia(); };
  const ciclo = t => {
    const dt = Math.min(64, t - ultimo || 16); ultimo = t; let vivo = false;
    header.classList.toggle('is-scrolled', scrollY > innerHeight * .5 || (!$('.apertura') && scrollY > 40));
    css(header, '--sp', clamp(scrollY / Math.max(1, root.scrollHeight - innerHeight)).toFixed(4));
    for (const s of scene) {
      const vicina = s.top - scrollY < innerHeight * 1.3 && s.top + s.h - scrollY > -innerHeight * .3;
      if (!vicina && s.cur !== null) { const f = clamp(s.misura(s)); if (f !== s.cur && (f === 0 || f === 1)) { s.cur = f; s.passo(f, s); } continue; }
      if (!vicina) continue;
      const meta = clamp(s.misura(s)), prima = s.cur;
      s.cur = prima === null ? meta : mix(prima, meta, 1 - Math.exp(-dt / 95));
      if (Math.abs(meta - s.cur) < .0004) s.cur = meta; else vivo = true;
      if (s.cur !== prima) s.passo(s.cur, s);
    }
    giro = vivo ? requestAnimationFrame(ciclo) : 0;
    if (!vivo) ultimo = 0;
  };
  const sveglia = () => { if (!giro) giro = requestAnimationFrame(ciclo); };
  addEventListener('scroll', sveglia, { passive: true });

  /* Titoli parola per parola (testo intero per gli screen reader) */
  const spezza = (h, dentro) => {
    const testo = h.textContent.replace(/\s+/g, ' ').trim();
    const sr = document.createElement('span'); sr.className = 'sr'; sr.textContent = testo;
    const vis = document.createElement('span'); vis.setAttribute('aria-hidden', 'true');
    testo.split(' ').forEach((t, k) => { vis.append(dentro(t, k), ' '); });
    h.replaceChildren(sr, vis);
  };
  if (!reduce) $$('h1, .head h2, .prose h2, .band h2, .quote-aside h2').forEach(h => {
    spezza(h, (t, k) => {
      const w = document.createElement('span'), i = document.createElement('span');
      w.className = 'w'; i.textContent = t; css(i, '--wi', k); w.append(i); return w;
    });
    h.classList.add('righe');
    if (h.matches('h1')) css(h, '--wd', '200ms');
  });

  /* ---------- Apertura della home: foto che si alternano da sole, poi si chiudono nel cubo ---------- */
  const apertura = $('.apertura');
  if (apertura) {
    const dentro = $('.apertura-in'), imgs = $$('.apertura-in > img'), nomi = $$('.didascalia-testo span'), barre = $$('.barre i'), attesa = 5000;
    const tela = document.createElement('canvas'); tela.setAttribute('aria-hidden', 'true'); dentro.append(tela);
    let i = 0, timer = 0, ferma = false, occupato = false;
    const segna = () => {
      nomi.forEach((n, k) => n.classList.toggle('is-active', k === i));
      barre.forEach((b, k) => { b.classList.remove('is-run'); b.classList.toggle('is-done', k < i); });
      clearTimeout(timer);
      if (ferma) return;
      void dentro.offsetWidth; barre[i]?.classList.add('is-run');
      timer = setTimeout(() => vai(i + 1), attesa);
    };
    const vai = async n => {
      if (occupato) return; occupato = true;
      n = (n + imgs.length) % imgs.length; const im = imgs[n]; await pronta(im);
      const scambia = () => { imgs.forEach((m, k) => m.classList.toggle('is-active', k === n)); };
      i = n; segna();
      if (reduce || !im.naturalWidth) { scambia(); occupato = false; return; }
      const { x, w, h } = fit(tela, 1.5), R = Math.max(w, h) / 11, celle = reticolo(w, h, R), pos = getComputedStyle(im).objectPosition.split(' ').map(v => parseFloat(v) / 100);
      celle.forEach(e => e.d = clamp((e.x / w * .6 + (1 - e.y / h) * .4) * .85 + caso(e.r, e.c + n) * .15));
      anima(1500, p => {
        x.clearRect(0, 0, w, h); x.save(); x.beginPath();
        for (const e of celle) { const r = R * 1.03 * inOut(clamp((p * 1.55 - e.d) / .55)); if (r > .4) esagono(x, e.x, e.y, r); }
        x.clip(); cover(x, im, w, h, pos[0], pos[1]); x.restore();
      }, () => { scambia(); requestAnimationFrame(() => { x.clearRect(0, 0, w, h); occupato = false; }); });
    };
    document.addEventListener('visibilitychange', () => { ferma = document.hidden; segna(); });
    let x0 = null;
    dentro.parentElement.addEventListener('touchstart', e => { x0 = e.touches[0].clientX; }, { passive: true });
    dentro.parentElement.addEventListener('touchend', e => { const dx = e.changedTouches[0].clientX - x0; if (x0 !== null && Math.abs(dx) > 50) vai(i + (dx < 0 ? 1 : -1)); x0 = null; }, { passive: true });
    segna();

    if (!reduce) {
      const media = $('.apertura-media'), testo = $('.apertura-testo'), velo = $('.velo', media), man = $('.manifesto'), linee = $('.cubo-linee');
      const par = $('p', man), parole = [];
      spezza(par, t => { const s = document.createElement('span'); s.className = 'p'; s.textContent = t; parole.push(s); return s; });
      let g;
      const geo = () => {
        const w = media.clientWidth, h = media.clientHeight, m = small(), alto = header.offsetHeight;
        const R = m ? Math.min(w * .44, h * (h < 640 ? .19 : .235)) : Math.min(h * .4, w * .245), cx = m ? w / 2 : w * .74, cy = m ? alto + R + h * .025 : h * .53;
        const a = S3 * R, s = Math.max(2 * R / h, 2 * a / w) * 1.06;
        g = { w, h, R, a, cx, cy, s, tx: cx - w * s / 2, ty: cy - h * s / 2 };
        css(linee, 'width', 2 * a + 'px'); css(linee, 'height', 2 * R + 'px'); css(linee, 'transform', `translate(${cx - a}px, ${cy - R}px)`);
      };
      geo(); addEventListener('resize', () => { geo(); });
      scena(apertura, percorso, p => {
        const k = inOut(seg(p, .06, .56)), { w, h, R, a, cx, cy } = g, P = (x, y, X, Y) => `${mix(x, X, k).toFixed(1)}px ${mix(y, Y, k).toFixed(1)}px`;
        media.style.clipPath = k === 0 ? 'none' : `polygon(${[P(w / 2, 0, cx, cy - R), P(w, 0, cx + a, cy - R / 2), P(w, h, cx + a, cy + R / 2), P(w / 2, h, cx, cy + R), P(0, h, cx - a, cy + R / 2), P(0, 0, cx - a, cy - R / 2)].join()})`;
        dentro.style.transform = `translate(${mix(0, g.tx, k).toFixed(1)}px, ${mix(0, g.ty, k).toFixed(1)}px) scale(${mix(1, g.s, k).toFixed(4)})`;
        const via = seg(p, .02, .2);
        testo.style.opacity = 1 - via; testo.style.transform = `translateY(${-via * 60}px)`; testo.style.visibility = via === 1 ? 'hidden' : '';
        velo.style.opacity = 1 - seg(p, .12, .45);
        man.style.visibility = p > .5 ? 'visible' : 'hidden';
        const l = seg(p, .54, .86) * (parole.length + 3);
        parole.forEach((s, n) => css(s, '--o', (clamp((l - n) / 3) * seg(p, .5, .58)).toFixed(3)));
        css(man, '--link', seg(p, .84, .9).toFixed(3));
        linee.style.opacity = seg(p, .46, .54); css(linee, '--d', (1 - smooth(seg(p, .48, .8))).toFixed(4));
      });
    }
  }

  /* ---------- Prodotti: il cubo gira, una faccia per famiglia ---------- */
  const pista = $('.prodotti-pista');
  if (pista && !reduce) {
    const cubo = $('.cubo'), ombre = $$('.faccia i', cubo).slice(0, 4), voci = $$('.voce'), tappe = $$('.tappe i'), n = voci.length;
    let attiva = -1;
    $$('.faccia img', cubo).forEach(im => im.decoding = 'async');
    const posa = p => {
      const x = Math.min(p * n, n - .0001), base = Math.floor(x), f = x - base;
      const giro = base < n - 1 ? smooth(seg(f, .52, 1)) : 0, ry = -(base + giro) * 90 + 24;
      cubo.style.transform = `rotateX(${(-17 - Math.sin(giro * Math.PI) * 12).toFixed(2)}deg) rotateY(${ry.toFixed(2)}deg)`;
      ombre.forEach((o, k) => { const ang = (ry + k * 90 + 14) * Math.PI / 180; o.style.opacity = clamp(.62 * (1 - Math.cos(ang))).toFixed(3); });
      tappe.forEach((t, k) => css(t, '--t', clamp(x - k).toFixed(3)));
      const a = Math.min(n - 1, base + (giro > .5 ? 1 : 0));
      if (a !== attiva) { attiva = a; voci.forEach((v, k) => { v.classList.toggle('is-active', k === a); v.style.pointerEvents = k === a ? '' : 'none'; }); }
    };
    posa(0); scena(pista, percorso, posa);
    // da tastiera: portando il fuoco su una voce la pagina scorre fino alla sua faccia
    voci.forEach((v, k) => v.addEventListener('focusin', () => { if (k !== attiva) scrollTo({ top: pista.getBoundingClientRect().top + scrollY + (k + .3) / n * (pista.offsetHeight - innerHeight), behavior: 'instant' }); }));
    voci.forEach(v => { v.style.visibility = 'visible'; });
  }

  /* ---------- Dal disegno alla casa: la foto si posa tessera per tessera sul disegno ---------- */
  const cantiere = $('.cantiere');
  if (cantiere && !reduce) {
    const box = $('.cantiere-foto', cantiere), [dis, foto] = $$('img', box), tela = $('canvas', box), passi = $$('.passi li', cantiere), testi = $('.cantiere-testi', cantiere);
    let pronte = false, celle = [], chiave = '', att = -1, ora = 0;
    const posa = p => {
      ora = p;
      const a = p < .3 ? 0 : p < .8 ? 1 : 2;
      if (a !== att) { att = a; passi.forEach((l, k) => { l.classList.toggle('is-active', k === a); }); }
      if (!pronte) return;
      const t0 = fit(tela, 1.5), { x, w } = t0;
      const h = small() ? t0.h - testi.offsetHeight + 36 : t0.h;             // su telefono la foto sta sopra al riquadro del testo
      x.fillStyle = NOTTE; x.fillRect(0, 0, w, t0.h);
      if (chiave !== w + 'x' + h) {
        chiave = w + 'x' + h; const R = Math.max(46, Math.max(w, h) / 15);
        celle = reticolo(w, h, R).map(e => ({ ...e, R, d: clamp((1 - e.y / h) * .62 + Math.abs(e.x / w - .5) * .36 + caso(e.r, e.c) * .1) }));
      }
      x.save(); x.beginPath(); x.rect(0, 0, w, h); x.clip();
      const tira = inOut(seg(p, .0, .26)), q = seg(p, .3, .86);
      if (q < 1) {
        x.save(); x.beginPath(); x.rect(0, 0, w * tira, h); x.clip(); cover(x, dis, w, h); x.restore();
        if (tira > 0 && tira < 1) { x.fillStyle = '#cfa968'; x.fillRect(w * tira - 1, 0, 1.5, h); }
      }
      if (q >= 1) { cover(x, foto, w, h); x.restore(); return; }
      if (q > 0) {
        const attive = [];
        x.save(); x.beginPath();
        for (const e of celle) { const t = clamp((q * 1.35 - e.d) / .35); if (t <= 0) continue; const r = e.R * 1.02 * inOut(t); esagono(x, e.x, e.y, r); if (t < 1) attive.push([e, r, t]); }
        x.clip(); cover(x, foto, w, h); x.restore();
        x.lineWidth = 1.2; x.strokeStyle = '#cfa968';
        for (const [e, r, t] of attive) { x.globalAlpha = Math.sin(t * Math.PI); x.beginPath(); esagono(x, e.x, e.y, r); const A = S3 * r; x.moveTo(e.x - A, e.y - r / 2); x.lineTo(e.x, e.y); x.lineTo(e.x + A, e.y - r / 2); x.moveTo(e.x, e.y); x.lineTo(e.x, e.y + r); x.stroke(); }
        x.globalAlpha = 1;
      }
      x.restore();
    };
    new IntersectionObserver((en, o) => { if (en[0].isIntersecting) { o.disconnect(); Promise.all([pronta(dis), pronta(foto)]).then(() => { pronte = true; posa(ora); }); } }, { rootMargin: '150% 0px' }).observe(cantiere);
    posa(0); scena(cantiere, percorso, posa); addEventListener('resize', () => posa(ora));
  }

  /* ---------- Abbinamenti: stanza in assonometria piastrellata con le combinazioni ---------- */
  const abbina = $('.abbina');
  if (abbina) {
    const N = 6, tela = $('canvas', abbina), tasti = $$('.campione', abbina), note = $$('.abbina-nota p', abbina), richiesta = $('[data-quote]', abbina);
    const PAL = {
      calacatta: { sx: 'calacatta', dx: 'calacatta', pav: 'rovere', mobile: [38, 80, 68], metallo: '#c79a52', fondo: '#dcd5c8', panca: [120, 84, 52], telo: '#e9e2d4' },
      alpi: { sx: 'intonaco', dx: 'verde-alpi', pav: 'travertino', mobile: [134, 93, 58], metallo: '#cfa257', fondo: '#cdd4c9', panca: [134, 93, 58], telo: '#24594b' },
      marquinia: { sx: 'cemento', dx: 'marquinia', pav: 'rovere', mobile: [58, 56, 56], metallo: '#bd7548', fondo: '#d3cfc9', panca: [44, 43, 45], telo: '#c98a63' },
      maiolica: { sx: 'intonaco', dx: 'maiolica', pav: 'cotto', mobile: [236, 228, 211], metallo: '#a8782f', fondo: '#e4d3ba', panca: [150, 104, 64], telo: '#23467f' }
    };
    const tex = {}, carica = n => tex[n] ??= (() => { const im = new Image(); im.src = 'assets/img/materiali/' + n + '.webp'; im.ok = im.decode().catch(() => {}); return im; })();
    let sel = 'calacatta', prima = null, prog = 1, corsa = 0;
    const rgb = (c, k = 1) => `rgb(${c.map(v => Math.round(clamp(v * k, 0, 255))).join()})`;
    const disegna = () => {
      const { x, w, h } = fit(tela, 2), base = x.getTransform(), u = h / 13.2, cx = w / 2, cy = h / 2 - .45 * u, c = S3 * u, s = u / 2;
      const P = (i, j, k = 0) => [cx + (i - j) * c, cy + (i + j) * s - k * u];
      const poli = (pt, col) => { x.beginPath(); pt.forEach((q, n) => n ? x.lineTo(...q) : x.moveTo(...q)); x.closePath(); x.fillStyle = col; x.fill(); };
      const piano = (o, ax, ay, bx, by) => { x.setTransform(base.a * ax, base.a * ay, base.a * bx, base.a * by, base.a * o[0], base.a * o[1]); };
      const A = PAL[sel], B = prima && PAL[prima], tinta = k => B ? A[k].map((v, n) => mix(B[k][n], v, prog)) : A[k], legno = tinta('panca');
      x.clearRect(0, 0, w, h);
      // ombra a terra
      const g0 = x.createRadialGradient(0, 0, 0, 0, 0, 5.2 * u); g0.addColorStop(0, 'rgba(16,32,27,.3)'); g0.addColorStop(1, 'rgba(16,32,27,0)');
      x.save(); x.translate(cx, cy + 5.1 * u); x.scale(1, .36); x.fillStyle = g0; x.fillRect(-w, -h, w * 2, h * 2); x.restore();
      const facce = [
        ['pav', (a, b) => P(a, b), c, s, -c, s, (a, b) => [a, b], (a, b) => (a + b) / (2 * N)],
        ['dx', (a, b) => P(a, 0, N - b), c, s, 0, u, (a, b) => [a, b], (a, b) => (a + N - b) / (2 * N)],
        ['sx', (a, b) => P(0, N - a, N - b), c, -s, 0, u, (a, b) => [a, b], (a, b) => (N - a + N - b) / (2 * N)]
      ];
      for (const [chi, o, ax, ay, bx, by, src, dist] of facce) for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) {
        const d = dist(a + .5, b + .5) * .8 + caso(a + chi.length * 7, b) * .2, t = clamp((prog * 1.5 - d) / .5);
        const nome = t > .5 || !B ? A[chi] : B[chi], im = tex[nome];
        const f = B ? Math.abs(Math.cos(t * Math.PI)) : inOut(t);
        if (!im?.naturalWidth || f < .02) continue;
        const q = im.naturalWidth / N, [sa, sb] = src(a, b);
        piano(o(a, b), ax, ay, bx, by); x.translate(.5, .5); x.scale(f, B ? 1 : f); x.translate(-.5, -.5);
        x.drawImage(im, sa * q, sb * q, q, q, .008, .008, .984, .984);
      }
      x.setTransform(base);
      const v = B ? 1 : seg(prog, .55, 1); if (!v) return;
      x.globalAlpha = v;
      // luce: parete sinistra in ombra, angoli più scuri
      const vel = (pt, x0, y0, x1, y1, a0, a1) => { const g = x.createLinearGradient(x0, y0, x1, y1); g.addColorStop(0, `rgba(10,24,20,${a0})`); g.addColorStop(1, `rgba(10,24,20,${a1})`); poli(pt, g); };
      const O = P(0, 0), T = P(0, 0, N);
      vel([O, P(0, N), P(0, N, N), T], O[0], 0, P(0, N)[0], 0, .42, .16);
      vel([O, P(N, 0), P(N, 0, N), T], O[0], 0, P(2.6, 0)[0], 0, .26, 0);
      vel([O, P(N, 0), P(N, N), P(0, N)], O[0], O[1], P(3, 3)[0], P(3, 3)[1], .34, 0);
      // lama di luce sulla parete e sul pavimento
      x.save(); x.globalCompositeOperation = 'soft-light'; x.globalAlpha = .55 * v; poli([P(3.9, 0, N), P(5.3, 0, N), P(3.6, 0), P(2.2, 0)], '#fff3d6'); poli([P(2.2, 0), P(3.6, 0), P(5.4, 6), P(4, 6)], '#fff3d6'); x.restore(); x.globalAlpha = v;

      const scatola = (i0, i1, j0, j1, k0, k1, col) => {
        poli([P(i0, j1, k0), P(i1, j1, k0), P(i1, j1, k1), P(i0, j1, k1)], rgb(col, .78));
        poli([P(i1, j0, k0), P(i1, j1, k0), P(i1, j1, k1), P(i1, j0, k1)], rgb(col, .98));
        poli([P(i0, j0, k1), P(i1, j0, k1), P(i1, j1, k1), P(i0, j1, k1)], rgb(col, 1.2));
      };
      const ell = (i, j, k, r, col) => { const [px, py] = P(i, j, k); x.beginPath(); x.ellipse(px, py, 1.2247 * r * u, .7071 * r * u, 0, 0, 7); x.fillStyle = col; x.fill(); };
      const cilindro = (i, j, k0, k1, r0, r1, col, sopra) => {
        const [px] = P(i, j), g = x.createLinearGradient(px - 1.2 * r1 * u, 0, px + 1.2 * r1 * u, 0); g.addColorStop(0, rgb(col, .7)); g.addColorStop(.6, rgb(col, 1.02)); g.addColorStop(1, rgb(col, .86));
        for (let t = 0; t <= 1; t += .04) ell(i, j, mix(k0, k1, t), mix(r0, r1, Math.sqrt(t)), g); ell(i, j, k1, r1, sopra);
      };
      const ombra = (i0, i1, j0, j1, k, m = .2) => { x.save(); x.filter = `blur(${u * .14}px)`; poli([P(i0, j0, k), P(i1, j0, k), P(i1, j1, k), P(i0, j1, k)], `rgba(8,20,16,${m})`); x.restore(); };

      // specchio tondo a parete
      piano(P(0, 0), c, s, 0, -u);
      x.beginPath(); x.arc(3.1, 4.15, 1.12, 0, 7); x.fillStyle = 'rgba(8,20,16,.28)'; x.fill();
      x.beginPath(); x.arc(3.02, 4.2, 1.1, 0, 7); x.fillStyle = A.metallo; x.fill();
      const gs = x.createLinearGradient(2, 5.2, 4, 3.2); gs.addColorStop(0, '#f4f3ee'); gs.addColorStop(.48, '#bcc6c1'); gs.addColorStop(.52, '#d6dcd7'); gs.addColorStop(1, '#93a39c');
      x.beginPath(); x.arc(3.02, 4.2, 1.02, 0, 7); x.fillStyle = gs; x.fill(); x.setTransform(base);
      // mobile sospeso, piano, lavabo, rubinetto
      ombra(1.2, 5, 0, 1.5, 0, .3);
      scatola(1.3, 4.8, 0, 1.25, 1.35, 2.2, tinta('mobile')); scatola(1.25, 4.85, 0, 1.3, 2.2, 2.32, [233, 228, 218]);
      x.strokeStyle = 'rgba(8,20,16,.35)'; x.lineWidth = Math.max(1, u * .02); x.beginPath(); x.moveTo(...P(3.05, 1.25, 1.35)); x.lineTo(...P(3.05, 1.25, 2.2)); x.stroke();
      cilindro(3.05, .66, 2.32, 2.72, .3, .5, [240, 238, 232], '#fbfaf6'); ell(3.05, .66, 2.71, .43, '#cfd1cb'); ell(3.05, .69, 2.66, .34, '#e6e7e1');
      x.strokeStyle = A.metallo; x.lineWidth = u * .085; x.lineCap = 'round'; x.lineJoin = 'round'; x.beginPath(); x.moveTo(...P(3.05, .04, 3.12)); x.lineTo(...P(3.05, .5, 3.12)); x.lineTo(...P(3.05, .5, 2.98)); x.stroke();
      // vasca ovale: strati sovrapposti
      const vasca = (k, d) => { x.beginPath(); for (let n = 0; n <= 48; n++) { const a = n / 48 * Math.PI * 2, ca = Math.cos(a), sa = Math.sin(a), e = .8; const q = P(1.45 + Math.sign(ca) * Math.abs(ca) ** e * (.88 * d), 3.75 + Math.sign(sa) * Math.abs(sa) ** e * (1.72 * d), k); n ? x.lineTo(...q) : x.moveTo(...q); } x.closePath(); };
      ombra(.7, 2.5, 2.1, 5.6, 0, .32);
      const [va] = P(1.45, 5.4), [vb] = P(2.4, 2.2), gv = x.createLinearGradient(va, 0, vb, 0); gv.addColorStop(0, '#b9bab2'); gv.addColorStop(.55, '#efede6'); gv.addColorStop(1, '#d6d5cd');
      for (let t = 0; t <= 1; t += .025) { vasca(t * 1.28, .8 + .2 * Math.sqrt(t)); x.fillStyle = gv; x.fill(); }
      vasca(1.29, 1); x.fillStyle = '#fcfbf7'; x.fill(); vasca(1.28, .88); x.fillStyle = '#aeb5ae'; x.fill(); vasca(1.02, .8); x.fillStyle = '#d9ddd6'; x.fill();
      // rubinetto della vasca
      x.strokeStyle = A.metallo; x.lineWidth = u * .085; x.beginPath(); x.moveTo(...P(.32, 3.75)); x.lineTo(...P(.32, 3.75, 2.05)); x.lineTo(...P(.85, 3.75, 2.05)); x.lineTo(...P(.85, 3.75, 1.85)); x.stroke();
      // sgabello con asciugamani
      ombra(3.55, 4.75, 3.6, 4.8, 0, .28);
      cilindro(4.1, 4.1, 0, 1.0, .44, .46, legno, rgb(legno, 1.25));
      const telo = A.telo.match(/\w\w/g).map(v => parseInt(v, 16)); scatola(3.8, 4.4, 3.8, 4.4, 1.0, 1.17, telo); scatola(3.83, 4.37, 3.83, 4.37, 1.17, 1.33, [238, 233, 222]);
      // lampada
      const L = P(1.45, 3.75, 4.6), H = P(1.45, 3.75, 7.4); x.strokeStyle = A.metallo; x.lineWidth = Math.max(1, u * .028); x.beginPath(); x.moveTo(L[0], L[1]); x.lineTo(H[0], Math.max(0, H[1])); x.stroke();
      const al = x.createRadialGradient(L[0], L[1] + u * .4, 0, L[0], L[1] + u * .4, u * 2.1); al.addColorStop(0, 'rgba(255,231,176,.5)'); al.addColorStop(1, 'rgba(255,231,176,0)'); x.fillStyle = al; x.beginPath(); x.arc(L[0], L[1] + u * .4, u * 2.1, 0, 7); x.fill();
      const sf = x.createRadialGradient(L[0] - u * .1, L[1] + u * .25, 0, L[0], L[1] + u * .4, u * .42); sf.addColorStop(0, '#fffaf0'); sf.addColorStop(1, '#f3dba6'); x.fillStyle = sf; x.beginPath(); x.arc(L[0], L[1] + u * .4, u * .4, 0, 7); x.fill();
      x.fillStyle = A.metallo; x.fillRect(L[0] - u * .16, L[1] - u * .08, u * .32, u * .16);
      x.globalAlpha = 1;
    };
    const posa = async (nuovo, ms = 1500) => {
      const P0 = PAL[nuovo]; const mio = ++corsa;
      css(abbina, '--fondo', P0.fondo);
      tasti.forEach(t => t.setAttribute('aria-pressed', t.dataset.abbina === nuovo));
      note.forEach(n => { const a = n.dataset.abbina === nuovo; n.classList.toggle('is-active', a); n.setAttribute('aria-hidden', !a); });
      const t = tasti.find(b => b.dataset.abbina === nuovo); if (richiesta) richiesta.dataset.note = 'Mi piace l’abbinamento ' + t.textContent.trim() + '.';
      await Promise.all([P0.sx, P0.dx, P0.pav].map(n => carica(n).ok)); if (mio !== corsa) return;
      if (sel !== nuovo) prima = sel; sel = nuovo;
      if (reduce) { prog = 1; prima = null; disegna(); return; }
      const t0 = performance.now(), f = now => { if (mio !== corsa) return; prog = clamp((now - t0) / ms); disegna(); if (prog < 1) requestAnimationFrame(f); else if (prima) prima = nuovo; };
      requestAnimationFrame(f);
    };
    tasti.forEach(t => t.addEventListener('click', () => { if (t.dataset.abbina !== sel) posa(t.dataset.abbina); }));
    new IntersectionObserver((en, o) => { if (en[0].isIntersecting) { o.disconnect(); prog = 0; posa(sel, 2100).then(() => ['alpi', 'marquinia', 'maiolica'].forEach(n => ['sx', 'dx', 'pav'].forEach(k => carica(PAL[n][k])))); } }, { rootMargin: '0px 0px -28% 0px' }).observe(tela);
    addEventListener('resize', () => { if (tex[PAL[sel].pav]) disegna(); });
  }

  /* ---------- Pavimento a cubi animato: una luce lenta passa sulle facce ---------- */
  $$('.con-cubi').forEach(sez => {
    const c = document.createElement('canvas'); c.className = 'cubi'; c.setAttribute('aria-hidden', 'true'); sez.prepend(c);
    const fondo = getComputedStyle(sez).backgroundColor, trasp = fondo.replace('rgb(', 'rgba(').replace(')', ', 0)');
    let visibile = false, id = 0, ultimo = 0, px = -9999, py = -9999, mx = 0, my = 0, celle = [], chiave = '';
    const disegna = (t, intero) => {
      const { x, w, h } = fit(c, small() ? 1.25 : 1.5), R = clamp(w / 15, 46, 96);
      const su = c.getBoundingClientRect().top, y0 = intero ? 0 : Math.max(0, -su - 60), y1 = intero ? h : Math.min(h, innerHeight - su + 60); if (y1 <= y0) return;   // solo la parte sullo schermo
      x.save(); x.beginPath(); x.rect(0, y0, w, y1 - y0); x.clip();
      if (chiave !== w + 'x' + h) { chiave = w + 'x' + h; celle = reticolo(w, h, R); }
      px = mix(px, mx, .08); py = mix(py, my, .08);
      for (const e of celle) {
        if (e.y < y0 - R || e.y > y1 + R) continue;
        const onda = Math.sin(e.x * .0034 + e.y * .0052 - t * .00055 + caso(e.r, e.c) * .7), vic = Math.max(0, 1 - Math.hypot(e.x - px, e.y - py) / 300);
        const l = (onda > 0 ? onda ** 3 : 0) * .55 + vic * .75, a = S3 * R, r = R;
        [[0, -r, a, -r / 2, 0, 0, -a, -r / 2], [-a, -r / 2, 0, 0, 0, r, -a, r / 2], [a, -r / 2, 0, 0, 0, r, a, r / 2]].forEach((q, f) => {
          const k = l * [1, .35, .12][f]; x.beginPath(); x.moveTo(e.x + q[0], e.y + q[1]); x.lineTo(e.x + q[2], e.y + q[3]); x.lineTo(e.x + q[4], e.y + q[5]); x.lineTo(e.x + q[6], e.y + q[7]); x.closePath();
          x.fillStyle = `rgb(${[[17, 45, 38], [14, 38, 32], [12, 33, 28]][f].map((v, i) => Math.round(v + k * [38, 52, 44][i])).join()})`; x.fill(); x.strokeStyle = `rgba(207,169,104,${(.07 + l * .22).toFixed(3)})`; x.lineWidth = 1; x.stroke();
        });
      }
      const g = x.createLinearGradient(0, h * .72, 0, h); g.addColorStop(0, trasp); g.addColorStop(1, fondo); x.fillStyle = g; x.fillRect(0, h * .72, w, h * .28); x.restore();
    };
    const loop = t => { if (t - ultimo > (small() ? 62 : 32)) { ultimo = t; disegna(t); } id = visibile ? requestAnimationFrame(loop) : 0; };
    new IntersectionObserver(en => { visibile = en[0].isIntersecting; if (reduce) { disegna(2600, true); } else if (visibile && !id) id = requestAnimationFrame(loop); }).observe(sez);
    if (matchMedia('(hover: hover) and (pointer: fine)').matches) sez.addEventListener('pointermove', e => { const r = c.getBoundingClientRect(); mx = e.clientX - r.left; my = e.clientY - r.top; if (px < -5000) { px = mx; py = my; } });
    else { mx = px; my = py; }
  });

  /* ---------- Il resto: tessere tra le sezioni, foto a esagono, nastri dei marchi, insegna ---------- */
  if (!reduce) {
    $$('[data-tessere]').forEach(sez => {
      const c = document.createElement('canvas'); c.className = 'tessere'; c.setAttribute('aria-hidden', 'true'); sez.prepend(c);
      let celle, chiave = ''; const colore = getComputedStyle(sez).backgroundColor;
      scena(c, s => (scrollY + innerHeight - s.top) / (innerHeight * .62 + s.h), p => {
        const { x, w, h } = fit(c, 1.5), R = clamp(w / 17, 30, 84);
        if (chiave !== w + 'x' + h) { chiave = w + 'x' + h; celle = reticolo(w, h + R, R).map(e => { const y = h - e.y; return { ...e, y, q: clamp(e.y / h), k: caso(e.r + 3, e.c) }; }); }
        x.clearRect(0, 0, w, h); x.fillStyle = colore; x.beginPath();
        for (const e of celle) { const pieno = clamp(1.32 - e.q * 1.12 - e.k * .3), r = pieno < .32 ? 0 : R * 1.03 * pieno * inOut(clamp((p * 1.5 - e.q * .5 - e.k * .22) / .6)); if (r > .5) esagono(x, e.x, e.y, r); }
        x.fill();
      });
    });
    $$('.esa-foto').forEach(f => { const im = $('img', f); scena(f, passaggio, p => css(im, '--py', ((p - .5) * -13).toFixed(2) + '%')); });
    $$('.nastro').forEach((n, k) => {
      const li = $$('li', n); li.forEach(l => { const d = l.cloneNode(true); d.setAttribute('aria-hidden', 'true'); n.append(d); });
      scena(n, passaggio, p => { const lung = n.scrollWidth - innerWidth, corsa = Math.min(lung, innerWidth * 1.1); n.style.transform = `translateX(${(k % 2 ? -corsa * (1 - p) : -corsa * p).toFixed(1)}px)`; });
    });
    const insegna = $('.insegna');
    if (insegna) { insegna.replaceChildren(...[...insegna.textContent].map((l, k) => { const s = document.createElement('span'); s.textContent = l; css(s, '--k', k % 5); return s; })); scena(insegna, s => (scrollY + innerHeight - s.top) / (s.h * 1.6), p => css(insegna, '--f', smooth(p).toFixed(3))); }
  }

  /* Comparse all'ingresso nello schermo */
  const io = new IntersectionObserver(en => en.forEach(e => { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); e.target.scopri?.(); } }), { rootMargin: '0px 0px -12% 0px' });
  const iniziali = '.apertura, .page-head';
  if (!reduce) $$('.esa-foto').forEach(f => {
    const c = document.createElement('canvas'); css(c, 'position', 'absolute'); css(c, 'inset', '0'); css(c, 'width', '100%'); css(c, 'height', '100%'); f.append(c);
    const im = $('img', f), sez = f.closest('.section');
    const via = dissolvi(c, { colore: getComputedStyle(sez).backgroundColor, cx: .5, cy: 1, ms: 1500, fine: () => c.remove() });
    f.scopri = () => pronta(im).then(via);
  });
  $$('.righe, [data-reveal], .service, .esa, .esa-foto').forEach(el => { if (!el.closest(iniziali)) io.observe(el); });

  /* Apertura della pagina: subito, oppure quando l'intro si dissolve */
  const testata = $('.page-foto');
  let scopriTestata;
  if (testata && !reduce) {
    const c = document.createElement('canvas'); css(c, 'position', 'absolute'); css(c, 'inset', '0'); css(c, 'width', '100%'); css(c, 'height', '100%'); testata.append(c);
    scopriTestata = dissolvi(c, { cx: 1, cy: 0, ms: 1700, fine: () => c.remove() });
    const im = $('img', testata); scena(testata.parentElement, s => (scrollY - s.top) / s.h, p => { im.style.transform = `translateY(${(p * 14).toFixed(2)}%) scale(${(1 + p * .06).toFixed(3)})`; });
  }
  const start = () => {
    root.classList.add('is-loaded');
    $$(iniziali).forEach(z => $$('.righe, [data-reveal]', z).forEach(el => el.classList.add('is-in')));
    if (scopriTestata) pronta($('img', testata)).then(scopriTestata);
  };
  const intro = $('.splash');
  if (intro && !reduce && !root.classList.contains('splash-done') && getComputedStyle(intro).display !== 'none') {
    const tela = document.createElement('canvas'); intro.prepend(tela);
    const sciogli = dissolvi(tela, { cubi: true, ms: 1500, fine: () => { root.classList.add('splash-done'); intro.remove(); } });
    let fatto = false;
    const finish = () => { if (fatto) return; fatto = true; intro.classList.add('is-out'); sciogli(); setTimeout(start, 420); };
    intro.addEventListener('click', finish);
    addEventListener('keydown', e => { if (e.key === 'Escape' || e.key === 'Enter') finish(); }, { once: true });
    setTimeout(finish, 2300);
  } else { intro?.remove(); requestAnimationFrame(() => requestAnimationFrame(start)); }

  misura();
  addEventListener('resize', misura); addEventListener('load', misura);
  new ResizeObserver(misura).observe(document.body);
  document.fonts?.ready.then(misura);

  /* Toast */
  const toast = $('.toast'); let tt;
  const say = msg => { if (!toast) return; toast.textContent = msg; toast.classList.add('is-on'); clearTimeout(tt); tt = setTimeout(() => toast.classList.remove('is-on'), 4500); };

  /* Pulsanti "chiedi un preventivo per…" → modulo precompilato */
  $$('[data-quote]').forEach(b => b.addEventListener('click', () => { const f = $('#q-interesse'), m = $('#q-msg'); if (f) f.value = b.dataset.quote; if (m && b.dataset.note && !m.value.trim()) m.value = b.dataset.note; }));

  /* Modulo preventivo: etichette visibili, verifica all'uscita dal campo, errore vicino al campo */
  $$('form[data-quote-form]').forEach(form => {
    const rules = {
      nome: el => el.value.trim().length > 1,
      telefono: el => /^[0-9+ ]{6,}$/.test(el.value.trim()),
      privacy: el => el.checked
    };
    const check = el => { const ok = rules[el.name](el); el.setAttribute('aria-invalid', !ok); return ok; };
    Object.keys(rules).forEach(n => {
      const el = form.elements[n];
      el.addEventListener('blur', () => { if (el.type !== 'checkbox' && el.value) check(el); });
      el.addEventListener(el.type === 'checkbox' ? 'change' : 'input', () => { if (el.getAttribute('aria-invalid') === 'true') check(el); });
    });
    form.addEventListener('submit', e => {
      e.preventDefault();
      const bad = Object.keys(rules).map(n => form.elements[n]).filter(el => !check(el));
      if (bad.length) { bad[0].focus(); say('Controllate i campi segnati in rosso.'); return; }
      const d = new FormData(form);
      const lines = [
        ['Nome', d.get('nome')], ['Telefono', d.get('telefono')], ['Comune', d.get('comune')],
        ['Interesse', d.get('interesse')], ['Ambienti', d.getAll('ambienti').join(', ')],
        ['Metri quadri', d.get('mq')], ['Messaggio', d.get('messaggio')]
      ].filter(([, v]) => v && String(v).trim());
      const msg = 'Buongiorno, vorrei un preventivo gratuito.\n\n' + lines.map(([k, v]) => `${k}: ${String(v).trim()}`).join('\n');
      if (CONFIG.formEndpoint) fetch(CONFIG.formEndpoint, { method: 'POST', body: d, headers: { Accept: 'application/json' } }).catch(() => {});
      if (e.submitter?.value === 'email') location.href = `mailto:${CONFIG.email}?subject=${encodeURIComponent('Richiesta preventivo dal sito')}&body=${encodeURIComponent(msg)}`;
      else window.open(wa(msg), '_blank', 'noopener');
      say('Perfetto: inviate il messaggio e vi ricontattiamo al più presto.');
    });
  });
})();
