/* Euroceramiche — il viaggio in 3D.  Sorgente: tools/3d/src, si compila con `npm run build` in tools/3d */
import { THREE, clamp, seg, mix, liscio, studio, caricamento, affina, caso, V } from './base.js';
import { faiCubo } from './cubo.js';
import { faiProgetto } from './progetto.js';
import { faiGalleria } from './galleria.js';
import { faiPaese } from './paese.js';
import { faiStanza } from './stanza.js';
import { faiSguardo } from './sguardo.js';
import { vista, inquadra, atmosfera, furgoneU, TAGLIO, Y0 } from './regia.js';

const root = document.documentElement, $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
const rinuncia = () => { root.classList.remove('tre'); dispatchEvent(new Event('viaggio-pronto')); };

function avvia() {
  const viaggio = $('.viaggio'), testata = $('.page-head[data-scena]');
  if (!root.classList.contains('tre') || !(viaggio || testata)) return rinuncia();
  const piccolo = () => innerWidth <= 860, mobile = piccolo() || matchMedia('(pointer: coarse)').matches;
  const tela = document.createElement('canvas'); tela.className = 'mondo'; tela.setAttribute('aria-hidden', 'true');
  let renderer; try { renderer = new THREE.WebGLRenderer({ canvas: tela, antialias: false, powerPreference: 'high-performance' }); } catch { return rinuncia(); }
  (viaggio ? document.body : testata).prepend(tela);
  renderer.toneMapping = THREE.ACESFilmicToneMapping; renderer.shadowMap.enabled = true; renderer.shadowMap.type = THREE.PCFShadowMap;
  const scena = new THREE.Scene(), cam = new THREE.PerspectiveCamera(35, 1, .1, 400); scena.environment = studio(renderer); scena.fog = new THREE.Fog('#0a1733', 8, 40);
  const sole = new THREE.DirectionalLight('#fff', 2), cielo = new THREE.HemisphereLight('#eaecf1', '#55536a', .6), dirSole = V(1.25, 1.35, .95).normalize(), dirSera = V(1.3, .85, .8).normalize(); sole.castShadow = true; sole.shadow.mapSize.setScalar(mobile ? 2048 : 4096); sole.shadow.radius = 2.5; sole.shadow.normalBias = .02; scena.add(sole, sole.target, cielo);
  // cielo: due colori che seguono l'orizzonte
  const volta = new THREE.Mesh(new THREE.SphereGeometry(1, 32, 24), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, depthTest: false, fog: false, uniforms: { a: { value: new THREE.Color() }, b: { value: new THREE.Color() }, st: { value: 0 } },
    vertexShader: 'varying vec3 d; void main(){ d = position; gl_Position = projectionMatrix * vec4(mat3(viewMatrix) * position * 10., 1.); }',
    fragmentShader: `uniform vec3 a, b; uniform float st; varying vec3 d; float h(vec3 p){ return fract(sin(dot(p, vec3(12.98, 78.2, 37.7))) * 43758.5); }
      void main(){ vec3 n = normalize(d); vec3 c = mix(b, a, smoothstep(-.02, .62, n.y)); vec3 q = floor(n * 130.); float s = step(.9972, h(q)) * smoothstep(.5, .0, length(fract(n * 130.) - .5)) * st * smoothstep(.02, .4, n.y); c += s * vec3(1., .93, .8); c += (h(vec3(gl_FragCoord.xy, 1.)) - .5) / 255.; gl_FragColor = vec4(c, 1.);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
      }` })); volta.frustumCulled = false; volta.renderOrder = -10; scena.add(volta);
  // pulviscolo dorato, sempre intorno alla telecamera
  const nP = mobile ? 90 : 170, pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.Float32BufferAttribute(Array.from({ length: nP * 3 }, (_, i) => caso(i, 9)), 3));
  const pulv = new THREE.Points(pg, new THREE.ShaderMaterial({ transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, uniforms: { t: { value: 0 }, c: { value: V(0, 0, 0) }, k: { value: 1 }, h: { value: 800 } },
    vertexShader: 'uniform float t, k, h; uniform vec3 c; varying float o; void main(){ vec3 b = vec3(9.); vec3 p = position * b + vec3(sin(t * .11 + position.y * 40.) * .4, t * .05, cos(t * .09 + position.x * 40.) * .4); p = mod(p - c, b) - b * .5 + c; vec4 m = viewMatrix * vec4(p, 1.); float z = -m.z; o = smoothstep(.5, 1.6, z) * smoothstep(4.6, 2.6, z) * (.35 + .65 * abs(sin(t * .4 + position.z * 50.))) * k; gl_PointSize = h * .0075 * (.5 + position.x) / max(z, .3); gl_Position = projectionMatrix * m; }',
    fragmentShader: 'varying float o; void main(){ float d = length(gl_PointCoord - .5); gl_FragColor = vec4(vec3(.95, .8, .52) * smoothstep(.5, 0., d) * o * .5, 1.); }' })); pulv.frustumCulled = false; scena.add(pulv);

  const occhio = faiSguardo(renderer), U = occhio.U, pp = V(0, 0, 0), suSchermo = (x, y, z, dove) => { pp.set(x, y, z).project(cam); dove.set(pp.x * .5 + .5, pp.y * .5 + .5); };

  /* ---- i luoghi ---- */
  const L = {}, fai = { cubo: faiCubo, progetto: faiProgetto, galleria: faiGalleria, paese: () => faiPaese(vista, scena.environment), stanza: faiStanza };
  const modo = testata?.dataset.scena, servono = viaggio ? Object.keys(fai) : ({ cubo: ['cubo'], progetto: ['progetto'], paese: ['paese', 'stanza'] }[modo] || ['stanza']);
  servono.forEach(k => { L[k] = fai[k](); scena.add(L[k].g); });
  if (L.progetto && viaggio) L.progetto.g.position.set(0, -5, -22);
  if (L.stanza) L.stanza.g.position.y = Y0;
  // il paese sa svanire: serve al finale, quando resta solo la stanza
  const tinte = new Set(); if (L.paese) L.paese.g.traverse(o => { if (o.isMesh && !L.paese.furgone.g.getObjectById(o.id)) { o.renderOrder = o.geometry.type === 'CircleGeometry' ? -7 : -6; o.material.transparent = true; tinte.add(o.material); } });

  /* ---- telecamera ---- */
  let spazi = []; const libero = T => { let i = 0; while (i < spazi.length - 2 && T > spazi[i + 1][0]) i++; const a = spazi[i], b = spazi[i + 1]; return a ? mix(a[1], b[1], liscio(seg(T, a[0], b[0]))) : H * .64; };
  let lontano = 0, W = 0, H = 0, q = Math.max(devicePixelRatio || 1, mobile ? 2 : 1.5), mx = 0, my = 0, px = 0, py = 0; const mira = V(0, 0, 0);
  let limite = mobile ? 3.4e6 : 6e6;
  const misura = () => { const w = tela.clientWidth, h = tela.clientHeight; if (!w || (w === W && h === H)) return; W = w; H = h; const area = w * h; // la tela è sempre alla definizione dello schermo (fino al 4K); la scena si calcola a q punti per pixel e si rifinisce con la nitidezza
    renderer.setPixelRatio(Math.min(devicePixelRatio || 1, Math.sqrt(8.3e6 / area))); renderer.setSize(w, h, false); q = Math.min(q, limite > 7e6 ? 9 : 3, Math.sqrt(limite / area)); occhio.misura(Math.round(w * q), Math.round(h * q), w / h); };
  const punta = ([T, x, y, z, az, el, s, fov, o]) => {
    // sul telefono il soggetto si centra (e si rimpicciolisce) nello spazio libero sopra il testo
    lontano = 0; let su = .17 * o * H; if (viaggio && piccolo()) { const cima = libero(T), alto = Math.max(110, cima - 62); su = H / 2 - (62 + cima) / 2; const r = Math.max(1, .5 * H / alto); s *= r; lontano = s * (1 - 1 / r) / Math.tan(fov * Math.PI / 360); }
    const k = W / H < 1.1 ? Math.max(1, .86 / (W / H)) : 1, tg = Math.tan(fov * Math.PI / 360), d = s / tg, a = (az + px * 3) * Math.PI / 180, e = (el + py * 2) * Math.PI / 180;
    mira.set(x, y, z); cam.position.set(x + Math.sin(a) * Math.cos(e) * d, y + Math.sin(e) * d, z + Math.cos(a) * Math.cos(e) * d); cam.lookAt(mira);
    cam.fov = Math.atan(tg * k) * 360 / Math.PI; cam.aspect = W / H; cam.near = clamp(d * .06, .01, .6); cam.far = Math.max(60, d * 6 + 260);
    const sx = piccolo() ? 0 : -.19 * o * W, sy = piccolo() ? su : 0; cam.setViewOffset(W, H, sx, sy, W, H); cam.updateMatrixWorld();
  };
  let ombraR = 0;
  const illumina = (T, raggio) => {
    const [, a, b, fn, ff, si, sc, he, en, ex, fin] = atmosfera(T);
    volta.material.uniforms.a.value.copy(a); volta.material.uniforms.b.value.copy(b); volta.material.uniforms.st.value = seg(T, 9.9, 11.2) * .9; scena.fog.color.copy(b); scena.fog.near = fn + lontano; scena.fog.far = ff + lontano;
    sole.intensity = si; sole.color.copy(sc); cielo.intensity = he; cielo.color.set(T > TAGLIO && T < 7.9 ? '#7598ff' : '#eaecf1'); scena.environmentIntensity = en; renderer.toneMappingExposure = ex;
    if (L.paese) { L.paese.luciCase.emissiveIntensity = fin;  }
    sole.target.position.copy(mira); sole.position.copy(mira).addScaledVector(T > TAGLIO && T < 11 ? dirSera : dirSole, raggio * 2.2);
    if (raggio !== ombraR) { ombraR = raggio; const c = sole.shadow.camera; c.left = c.bottom = -raggio; c.right = c.top = raggio; c.near = .1; c.far = raggio * 5; c.updateProjectionMatrix(); }
  };

  /* ---- un istante del viaggio: T = capitolo, t = tempo lento ---- */
  const istante = (T, t, dt) => {
    const K = inquadra(T); punta(K);
    const primo = T < TAGLIO;
    L.cubo.g.visible = T < 1.3 || T > 10.95; L.progetto.g.visible = T > .55 && T < 2.4; L.galleria.g.visible = T > 1.7 && primo; L.stanza.g.visible = !primo; L.paese.g.visible = !primo && T < 10.32 && !(T > 9.12 && T < 9.98); L.paese.furgone.g.visible = T < 9.05;
    if (L.cubo.g.visible) {
      const fine = T > 5; L.cubo.g.position.set(0, fine ? 17 : 0, 0); L.cubo.g.scale.setScalar(fine ? 1.15 : .92); L.cubo.g.rotation.set(0, fine ? (12 - T) * 1.1 - .3 : -.12 + T * .5, 0);
      L.cubo.muovi(fine ? 1 - liscio(seg(T, 11.05, 11.62)) : liscio(seg(T, .12, .95)), t, fine ? null : cam);
    }
    if (L.progetto.g.visible) L.progetto.muovi(seg(T, .84, 1.86), t);
    if (L.galleria.g.visible) L.galleria.muovi(cam.position.z, t, liscio(seg(T, 5.5, 6)));
    if (!primo) {
      L.paese.muovi(furgoneU(T), T < 7.02 ? t : 0); const vivo = 1 - liscio(seg(T, 9.99, 10.31)); tinte.forEach(m => { m.opacity = vivo; });
      L.stanza.muovi({ posa: seg(T, 7.1, 8.02), arredo: seg(T, 7.98, 8.86), w: seg(T, 9.0, 10.04), acceso: liscio(seg(T, 8.62, 8.9)), cornice: seg(T, 10.36, 10.74) * (1 - seg(T, 11, 11.2)) }, t, dt);
      if (L.stanza.g.visible && T > 11.15) L.cubo.g.visible = true;
    }
    illumina(T, T < 1.4 ? 5 : primo ? 7 : T < 7 ? 30 : T > 11 ? 16 : 4.6);
    pulv.material.uniforms.t.value = t; pulv.material.uniforms.c.value.copy(cam.position); pulv.material.uniforms.k.value = T > 9 && T < 10.05 ? 0 : 1; pulv.material.uniforms.h.value = H * q;
    // lo sguardo: a fuoco il soggetto, il resto si scioglie; raggi quando il cubo si apre e in fondo alla galleria
    suSchermo(mira.x, mira.y, mira.z, U.centro.value); const s = L.cubo.g.visible ? L.cubo.scoppio : 0, porta = liscio(seg(T, 5.3, 5.95));
    if (porta > 0 && primo) suSchermo(0, 0, -111, U.luce.value); else suSchermo(0, L.cubo.g.position.y, 0, U.luce.value);
    U.raggi.value = primo ? Math.max(s * 1.5, porta * .5) : s * 1.4; U.lampo.value = s * .42;
    U.nitido.value = T > 9 && T < 10 ? .07 : .13; U.sfoca.value = .6 * liscio(seg(T, 9, 9.2)) * (1 - liscio(seg(T, 9.95, 10.1)));
    U.bagliore.value = T > 5.6 && primo ? mix(1, .35, seg(T, 5.6, 6)) : !primo && T < 7.2 ? 1.7 : 1;
  };

  /* ---- testate delle pagine interne: un luogo solo, che si anima all'ingresso ---- */
  const VISTE = {
    cubo: { luce: .2, da: [0, 0, 0, 0, -30, 14, 3.1, 30, 1], a: [0, 0, 0, 0, 14, 4, 2.75, 30, 1], muovi: (k, t) => L.cubo.muovi(1 - k, t) },
    progetto: { luce: 1.3, da: [0, 0, 1.6, 0, 6, 58, 4.6, 34, 1], a: [0, 0, 2.3, 0, 38, 24, 4, 34, 1], muovi: (k, t) => L.progetto.muovi(k, t) },
    vasca: { luce: 8.75, da: [0, -.5, 1.5, 0, 66, 20, 2.3, 34, 1], a: [0, -.5, 1.3, -.1, 40, 12, 1.75, 36, 1], muovi: (k, t, dt) => L.stanza.muovi({ posa: 1, arredo: mix(.02, 1, k), w: 1, acceso: liscio(seg(k, .6, 1)), cornice: 0 }, t, dt) },
    piastrelle: { luce: 8.1, da: [0, -.1, 1.7, -.1, 62, 30, 2.8, 32, 1], a: [0, -.2, 1.6, -.2, 38, 22, 2.25, 34, 1], muovi: (k, t, dt) => L.stanza.muovi({ posa: k, arredo: 0, w: 1, acceso: 0, cornice: 0 }, t, dt) },
    rubinetto: { luce: 9.3, da: [0, .35, Y0 + 1.1, -1.4, 34, 10, .3, 30, .95], a: [0, .35, Y0 + 1.07, -1.4, 10, 12, .17, 28, .95], muovi: (k, t, dt) => { const g = (t * .5 % 16) / 16; L.stanza.muovi({ posa: 1, arredo: 1, w: g < .25 ? .06 + g * 1.0 : mix(.31, .985, (g - .25) / .75), acceso: 1, cornice: 0 }, t, dt); } },
    paese: { luce: 6.5, da: [0, -8, 1, 16, 50, 34, 13, 34, .8], a: [0, 7, 1.7, 3, 40, 17, 6.4, 34, 1], muovi: (k, t, dt) => { L.paese.muovi(.35 + .65 * k, k < 1 ? t : 0); L.stanza.muovi({ posa: 1, arredo: 1, w: 1, acceso: 1, cornice: 0 }, t, dt); } },
  };

  /* ---- scorrimento → tempo del racconto, con inerzia da ripresa al rallentatore ---- */
  const tappe = $$('.tappa').map(el => ({ el, box: $('.tappa-testo', el), t0: +el.dataset.da, t1: +el.dataset.a, v0: +(el.dataset.v0 ?? el.dataset.da), v1: +(el.dataset.v1 ?? el.dataset.a), top: 0, h: 1, o: -1 }));
  const coda = $('.epilogo'); let codaTop = 1e9, fondo = 1;
  const geometria = () => { tappe.forEach(s => { const r = s.el.getBoundingClientRect(); s.top = r.top + scrollY; s.h = r.height; }); if (coda) codaTop = coda.getBoundingClientRect().top + scrollY; spazi = tappe.flatMap(s => { const y = innerHeight - $('.tappa-in', s.box).offsetHeight - (parseFloat(getComputedStyle(s.box).paddingBottom) || 0); return [[s.v0, y], [s.v1, y]]; }); spazi.push([11.25, innerHeight * .78]); fondo = Math.max(codaTop + 1, root.scrollHeight - innerHeight); };
  const daScroll = () => { const y = scrollY; if (y >= codaTop - innerHeight * .5) return 11 + clamp((y - codaTop + innerHeight * .5) / Math.max(innerHeight * 1.6, fondo - codaTop)); for (const s of tappe) if (y < s.top + s.h) return mix(s.t0, s.t1, clamp((y - s.top) / s.h)); return 11; };
  const velo = document.createElement('div'); velo.className = 'velo3d'; velo.setAttribute('aria-hidden', 'true'); if (viaggio) tela.after(velo);
  let salto = 0, veloOra = -1, quieto = 0, mPrima = 0;
  const mostra = T => {
    for (const s of tappe) {
      const e = liscio(seg(T, s.v0, s.v0 + .13)) * (s.t0 === 0 ? 1 : 1), u = liscio(seg(T, s.v1 - .12, s.v1)), k = s.v0 <= 0 ? 1 : e, o = k * (1 - u) * (1 - salto); if (o === s.o) continue; s.o = o;
      s.box.style.opacity = o.toFixed(3); s.box.style.setProperty('--gira', ((1 - k) * 34 - u * 28).toFixed(2) + 'deg'); s.box.style.setProperty('--sale', ((1 - k) * 60 - u * 70).toFixed(1) + 'px'); s.box.style.setProperty('--fondo', (-(1 - o) * 220).toFixed(1) + 'px'); s.box.classList.toggle('e-viva', o > .5);
    }
    const w = Math.max(liscio(seg(T, 5.9, 6.07)) * (1 - liscio(seg(T, 6.11, 6.3))), 0), v = Math.max(w, salto); if (v !== veloOra) { veloOra = v; velo.style.opacity = v.toFixed(3); velo.style.background = salto > w ? '#0a1733' : '#dcae72'; }
    guida.forEach((g, i) => g.classList.toggle('e-qui', i === (T < 1 ? 0 : T < 2 ? 1 : T < 6 ? 2 : T < 7 ? 3 : T < 8 ? 4 : T < 9 ? 5 : T < 10 ? 6 : 7)));
  };
  const guida = $$('.guida a');

  let giroPal = 0, T = 0, vel = 0, t = 0, prima = 0, fermo = 0, saltando = false, attivo = true, medie = [], ultimoCambio = 0, kk = 0, inizio = false;
  const segui = dt => {
    const m = daScroll(), d = m - T;
    // salto lungo (link, indice, colpo di dito fino in fondo): si abbassa il sipario, si aspetta che la pagina sia ferma e si riparte da lì
    quieto = Math.abs(m - mPrima) < 1e-3 ? quieto + dt : 0; mPrima = m;
    if (!saltando && (Math.abs(d) > 2.6 || (m > 11.12 && T < 10.7))) saltando = true;
    if (saltando) { salto = Math.min(1, salto + dt * 3.4); if (salto >= 1 && quieto > .12) { T = m; vel = 0; saltando = false; } return; }
    if (salto > 0) salto = Math.max(0, salto - dt * 1.7);
    const w = 3.1; let r = dt; while (r > 1e-5) { const p = Math.min(r, 1 / 120); vel += (w * w * (m - T) - 2 * w * vel) * p; const lim = .95 + Math.max(0, Math.abs(m - T) - .9) * 1.3; vel = clamp(vel, -lim, lim); T += vel * p; r -= p; }
    if (Math.abs(m - T) < 1e-5 && Math.abs(vel) < 1e-4) { T = m; vel = 0; }
  };
  let prova = 0, qPrima = q, deciso = false;
  const qualita = ms => {
    // si scende di definizione solo se serve a qualcosa: con il risparmio energetico i telefoni vanno a 30 quadri comunque, e allora si resta nitidi
    if (deciso || ms > 200) return; medie.push(ms); if (medie.length < 50) return; medie.sort((a, b) => a - b); const med = medie[25]; medie = [];
    if (prima - ultimoCambio < 900) return;
    if (prova) { if (med > prova * .88) { q = qPrima; deciso = true; W = 0; misura(); return; } prova = 0; }
    const minimo = Math.min(1.5, devicePixelRatio || 1); if (med > 21 && q > minimo) { qPrima = q; prova = med; q = Math.max(minimo, q * .74); ultimoCambio = prima; W = 0; misura(); }
  };
  let ultimaT = -1, giri = 0; sole.shadow.autoUpdate = false;
  const disegna = () => { giri++; if (Math.abs(T - ultimaT) > 2e-5 || giri % 4 === 0 || !viaggio || giroPal > t) { sole.shadow.needsUpdate = true; ultimaT = T; } occhio.disegna(scena, cam); };
  const ciclo = ora => {
    requestAnimationFrame(ciclo); if (!attivo || document.hidden) { prima = ora; return; }
    const ms = ora - prima, dt = Math.min(.05, ms / 1000); prima = ora; qualita(ms); misura();
    t += dt; px += (mx - px) * (1 - Math.exp(-dt * 2)); py += (my - py) * (1 - Math.exp(-dt * 2));
    if (viaggio) { segui(dt); istante(T, t, dt); mostra(T); } else { if (inizio) kk = Math.min(1, kk + dt / (modo === 'rubinetto' ? 5 : 7.5)); capo(kk, t, dt); }
    disegna();
  };
  const capo = (k, t, dt) => { const v = VISTE[modo], e = 1 - (1 - k) ** 2.6, s = clamp(scrollY / Math.max(1, H)); const K = v.da.map((x, i) => mix(x, v.a[i], e)); K[4] -= s * 26; K[5] += s * 14; punta(K); v.muovi(modo === 'rubinetto' ? 1 : liscio(k) * .5 + k * .5, t, dt); illumina(v.luce, modo === 'paese' ? 26 : modo === 'cubo' || modo === 'progetto' ? 7 : 4.6); if (modo !== 'paese') { volta.material.uniforms.a.value.set('#081224'); volta.material.uniforms.b.value.set('#14284c'); scena.fog.color.set('#14284c'); scena.fog.near = 60; scena.fog.far = 200; } pulv.material.uniforms.t.value = t; pulv.material.uniforms.c.value.copy(cam.position); pulv.material.uniforms.k.value = modo === 'rubinetto' ? 0 : 1; pulv.material.uniforms.h.value = H * q; suSchermo(mira.x, mira.y, mira.z, U.centro.value); U.luce.value.copy(U.centro.value); const sc = modo === 'cubo' ? L.cubo.scoppio : 0; U.raggi.value = sc * 1.3; U.lampo.value = sc * .5; U.sfoca.value = modo === 'rubinetto' ? .5 : 0; };

  if (matchMedia('(hover: hover) and (pointer: fine)').matches) addEventListener('pointermove', e => { mx = e.clientX / innerWidth * 2 - 1; my = e.clientY / innerHeight * 2 - 1; }, { passive: true });
  if (testata) new IntersectionObserver(e => { attivo = e[0].isIntersecting; }).observe(testata);
  $$('[data-abbina3d]').forEach(b => b.addEventListener('click', () => { const n = b.dataset.abbina3d; $$('[data-abbina3d]').forEach(x => x.setAttribute('aria-pressed', x === b)); $$('[data-nota3d]').forEach(x => x.classList.toggle('is-active', x.dataset.nota3d === n)); L.stanza.cambia(n); giroPal = t + 3; const c = $('[data-porta-abbinamento]'); if (c) c.dataset.note = `Mi piace l’abbinamento ${b.textContent.trim()}.`; }));
  const vaiA = v => { const s = tappe.find(s => v < s.t1) || tappe[tappe.length - 1]; scrollTo({ top: s.top + s.h * (v - s.t0) / (s.t1 - s.t0), behavior: 'instant' }); };
  tappe.forEach(s => s.box.addEventListener('focusin', () => { if (s.o < .5) vaiA(mix(s.v0, s.v1, .45)); }));
  guida.forEach(a => a.addEventListener('click', e => { e.preventDefault(); vaiA(+a.dataset.vai); }));
  tela.addEventListener('webglcontextlost', e => { e.preventDefault(); attivo = false; rinuncia(); tela.remove(); velo.remove(); });

  misura(); geometria(); addEventListener('resize', geometria); new ResizeObserver(geometria).observe(document.body); document.fonts?.ready.then(geometria);
  /* si scalda tutto prima di alzare il sipario: niente scatti la prima volta che un luogo compare */
  const scalda = async () => {
    const giro = viaggio ? [.1, .8, 1.5, 2.4, 3.4, 4.4, 5.4, 6.2, 6.6, 7.3, 8.4, 9.3, 9.72, 10.5, 11.6] : [0];
    for (const x of giro) { if (viaggio) istante(x, 0, 0); else capo(1, 0, 0); disegna(); await new Promise(r => setTimeout(r, 0)); }
    if (viaggio) { T = daScroll(); istante(T, 0, 0); mostra(T); } else capo(0, 0, 0); disegna();
    root.classList.add('tre-pronto'); dispatchEvent(new Event('viaggio-pronto')); setTimeout(() => { inizio = true; }, 250); const nitido = new Promise(r => setTimeout(r, 500)).then(() => affina(renderer));
    window.viaggio3d = { quadro: (x, y = 0, dt = 0) => { attivo = false; misura(); T = x; istante(x, y, dt); mostra(x); disegna(); }, capo: (k, y = 0, dt = 0) => { attivo = false; misura(); capo(k, y, dt); disegna(); }, get T() { return T; }, vaiA, q: () => q, occhio, nitido, pieno: v => { limite = v; q = 9; W = 0; misura(); }, conta: () => ({ ...occhio.peso, texture: renderer.info.memory.textures }) };
    prima = performance.now(); requestAnimationFrame(ciclo);
  };
  let partito = false; const parti = () => { if (!partito) { partito = true; Promise.resolve(document.fonts?.ready).then(scalda); } };
  caricamento.onLoad = parti; setTimeout(parti, 7000);
}
// durante l'intro si lascia prima comparire la scritta, poi si costruisce il mondo dietro al sipario
const intro = $('.splash');
if (intro && !root.classList.contains('splash-done') && getComputedStyle(intro).display !== 'none') setTimeout(avvia, 1150); else avvia();
