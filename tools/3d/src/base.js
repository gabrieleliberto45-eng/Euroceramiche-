/* Strumenti comuni: matematica, texture, materiali, luci riflesse */
import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
export { THREE, RoundedBoxGeometry };

export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
export const seg = (v, a, b) => clamp((v - a) / (b - a));
export const mix = (a, b, t) => a + (b - a) * t;
export const liscio = t => t * t * (3 - 2 * t);
export const liscio5 = t => t * t * t * (t * (t * 6 - 15) + 10);
export const posato = t => 1 - (1 - t) ** 4;                       // arriva deciso e si posa piano
export const caso = (n, k = 0) => { const v = Math.sin(n * 127.1 + k * 311.7 + 74.7) * 43758.5453; return v - Math.floor(v); };
export const spec = c => new THREE.Color(c);

export const COL = { notte: '#0a1733', blu: '#122a5c', blu2: '#1d428a', nebbia: '#b0bfd9', calacatta: '#f0ece4', travertino: '#e3dbcd', ottone: '#cfa968' };

/* ---- texture: se una foto non arriva resta un colore pieno, la scena funziona lo stesso ---- */
const MEDIA = { calacatta: '#dcdcdc', cemento: '#98958f', cotto: '#b26d4a', intonaco: '#ddd5c6', maiolica: '#8fa0b4', marquinia: '#242326', rovere: '#b18a5f', travertino: '#d6c5a8', 'marmo-blu': '#1e4287' };
const cache = new Map(), attesa = [];
export const caricamento = new THREE.LoadingManager();
const loader = new THREE.TextureLoader(caricamento);
export const texture = (url, colore = '#777', piena) => {
  if (cache.has(url)) return cache.get(url);
  const t = loader.load(url, undefined, undefined, () => { t.image = tinta(colore); t.needsUpdate = true; });
  t.colorSpace = THREE.SRGBColorSpace; t.wrapS = t.wrapT = THREE.RepeatWrapping; t.anisotropy = 16;
  cache.set(url, t); if (piena) attesa.push([t, piena]); return t;
};
/* a sipario alzato arrivano le superfici a definizione piena, una alla volta e senza fermare il movimento */
export const affina = async renderer => {
  while (attesa.length) { const [t, url] = attesa.shift(), prima = t.image, im = new Image(); im.crossOrigin = 'anonymous'; im.src = url; try { await im.decode(); } catch { continue; } await new Promise(r => requestAnimationFrame(r)); t.dispose(); t.image = im; t.needsUpdate = true; try { renderer.initTexture(t); } catch { t.image = prima; t.needsUpdate = true; } await new Promise(r => setTimeout(r, 60)); }
};
const tinta = c => { const k = document.createElement('canvas'); k.width = k.height = 4; const x = k.getContext('2d'); x.fillStyle = c; x.fillRect(0, 0, 4, 4); return k; };
export const pietra = nome => texture(`assets/img/materiali/${nome}.webp`, MEDIA[nome], `assets/img/materiali/hd/${nome}.webp`);
export const dipinta = (w, h, disegna, srgb = true) => {
  const k = document.createElement('canvas'); k.width = w; k.height = h; disegna(k.getContext('2d'), w, h);
  const t = new THREE.CanvasTexture(k); if (srgb) t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; return t;
};

/* ---- materiali ---- */
export const LUCIDO = { calacatta: .2, marquinia: .16, 'marmo-blu': .16, travertino: .42, rovere: .5, cotto: .62, cemento: .55, intonaco: .8, maiolica: .18 };
export const marmo = (nome, extra = {}) => new THREE.MeshStandardMaterial({ map: pietra(nome), roughness: LUCIDO[nome] ?? .4, metalness: 0, ...extra });
export const ottone = new THREE.MeshStandardMaterial({ color: '#d3a75c', roughness: .22, metalness: 1 });
export const ottoneSat = new THREE.MeshStandardMaterial({ color: '#c79d58', roughness: .42, metalness: 1 });
export const oro = new THREE.MeshBasicMaterial({ color: '#e2bf7d', toneMapped: false, fog: true });
export const tintaUnita = (color, roughness = .7, extra = {}) => new THREE.MeshStandardMaterial({ color, roughness, ...extra });

/* ---- luci riflesse: uno studio fotografico con pannelli morbidi, trasformato in mappa ambiente ---- */
export const studio = renderer => {
  const s = new THREE.Scene(); s.background = new THREE.Color('#343840');
  const pan = (w, h, x, y, z, c, k) => { const m = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshBasicMaterial({ color: new THREE.Color(c).multiplyScalar(k), side: THREE.DoubleSide })); m.position.set(x, y, z); m.lookAt(0, 0, 0); s.add(m); };
  pan(9, 6, 0, 8, 1, '#fff4e2', 7); pan(3, 9, -9, 2, 3, '#dfeeff', 4.5); pan(2, 10, 8, 1, 5, '#ffe0b0', 6);
  pan(10, 2.4, 0, 1.5, -9, '#fff0dc', 3); pan(14, 14, 0, -8, 0, '#6a604f', 1); pan(18, 7, 2, -1, 12, '#b8ab92', .85); pan(8, 9, 13, 0, -2, '#c9b48c', .5); pan(1, 7, 3.4, 3, 9, '#ffffff', 5);
  const g = new THREE.PMREMGenerator(renderer), t = g.fromScene(s, .035).texture; g.dispose(); return t;
};

/* ---- segmenti spessi che si disegnano: ogni tratto è un'asta che cresce da un capo all'altro ---- */
const Y = new THREE.Vector3(0, 1, 0), _d = new THREE.Vector3(), _q = new THREE.Quaternion(), _m = new THREE.Matrix4(), _p = new THREE.Vector3(), _s = new THREE.Vector3();
export class Tratti {
  constructor(segmenti, spessore = .012, materiale = oro) {
    this.seg = segmenti; this.r = spessore;
    const g = new THREE.CylinderGeometry(1, 1, 1, 6, 1); g.translate(0, .5, 0);
    this.mesh = new THREE.InstancedMesh(g, materiale, segmenti.length); this.mesh.frustumCulled = false;
    this.dati = segmenti.map(({ a, b, da, a1, r = 1 }) => { _d.subVectors(b, a); const l = _d.length(); return { a, l, da, a1, r, q: new THREE.Quaternion().setFromUnitVectors(Y, _d.normalize()) }; });
    this.u = -1; this.disegna(0);
  }
  disegna(u) {
    if (u === this.u) return; this.u = u;
    this.dati.forEach((s, i) => { const k = liscio(seg(u, s.da, s.a1)), r = k > 0 ? this.r * s.r : 0; _m.compose(s.a, s.q, _s.set(r, Math.max(1e-5, s.l * k), r)); this.mesh.setMatrixAt(i, _m); });
    this.mesh.instanceMatrix.needsUpdate = true;
  }
}
export const V = (x, y, z) => new THREE.Vector3(x, y, z);

/* ombra di contatto: macchia morbida sotto agli oggetti */
let macchia;
export const contatto = (w, d, forza = .5) => {
  macchia ??= dipinta(128, 128, (x, a) => { const g = x.createRadialGradient(64, 64, 6, 64, 64, 64); g.addColorStop(0, 'rgba(8,12,18,1)'); g.addColorStop(.5, 'rgba(8,12,18,.5)'); g.addColorStop(1, 'rgba(8,12,18,0)'); x.fillStyle = g; x.fillRect(0, 0, a, a); });
  const m = new THREE.Mesh(new THREE.PlaneGeometry(w, d), new THREE.MeshBasicMaterial({ map: macchia, transparent: true, opacity: forza, depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }));
  m.rotation.x = -Math.PI / 2; m.renderOrder = 1; return m;
};
