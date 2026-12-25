/* La regia: dove guarda la telecamera e com'è la luce, capitolo per capitolo.
   T va da 0 a 12. Ogni posa: T, bersaglio x y z, giro°, altezza°, mezza altezza inquadrata, focale°, scarto per lasciare posto al testo */
import { strada } from './paese.js';
import { INIZIO, PASSO, PIANO } from './galleria.js';
import { THREE, clamp, seg, mix, liscio, spec } from './base.js';

export const furgoneU = T => { const k = seg(T, 6.0, 7.02); return .1 + .9 * (1 - (1 - k) ** 1.7); };
const van = T => { const p = strada.getPointAt(Math.min(.9999, furgoneU(T))); return [p.x, 1.4, p.z]; };
const Y0 = .25;                                                       // quota del pavimento della stanza nel paese

const prima = [
  [0, 0, 0, 0, -13, 5, 2.95, 30, 1], [.4, 0, 0, 0, 3, 1, 2.6, 30, .9], [.78, 0, -.2, -2.6, 9, 3, 1.7, 32, .3], [1.0, 0, -4, -19.5, 9, 36, 3.9, 34, .4],
  [1.24, 0, -5, -22, 6, 56, 4.5, 34, 1], [1.5, 0, -4.8, -22, 26, 44, 4.3, 34, 1], [1.76, 0, -3, -22, 34, 22, 3.9, 36, 1], [1.96, -.2, -2.9, -24, 12, 9, 3, 38, .5], [2.12, 0, -3.1, -32, 0, 2, 2.2, 40, .2],
];
for (let i = 0; i < 4; i++) {
  const l = i % 2 ? -1 : 1, z = INIZIO - i * PASSO, T = 2 + i, y = PIANO + 1.95;
  prima.push([T + .36, l * 1.95, y, z, -l * 5, 2, 1.95, 38, 1], [T + .7, l * 1.95, y - .03, z, l * 9, 1, 1.72, 38, 1]);
  if (i < 3) prima.push([T + .98, l * .2, y + .1, z - 5.5, l * 4, 3, 2.1, 42, .25]);
}
prima.push([5.96, 0, PIANO + 2.6, INIZIO - 3 * PASSO - 9, 0, 0, 2.1, 40, .1], [6.09, 0, PIANO + 3, INIZIO - 3 * PASSO - 20, 0, 0, 2.2, 40, 0]);

/* nei primi quattro fotogrammi il bersaglio è relativo al furgone (ultima colonna = quanto lo si segue) */
const dopo = [
  [6.09, 5, .4, -3, 62, 27, 15, 34, .4, 1], [6.32, .4, .2, 0, 44, 15, 5.4, 34, 1, 1], [6.6, .2, .2, 0, 24, 12, 4.6, 34, 1, 1], [6.86, 1.2, .8, 1.4, 38, 20, 6.8, 34, .9, .75],
  [7.08, .2, Y0 + 1.5, .2, 46, 33, 3.7, 32, 1], [7.4, -.2, Y0 + 1.45, -.2, 38, 17, 2.35, 38, .9], [7.78, -.25, Y0 + 1.35, -.3, 27, 11, 1.95, 40, .9],
  [8.1, -.3, Y0 + 1.25, -.2, 54, 14, 2.0, 38, 1], [8.5, -.1, Y0 + 1.2, -.4, 36, 12, 1.85, 38, 1], [8.84, .1, Y0 + 1.3, -.9, 20, 8, 1.35, 36, 1],
  [9.08, .35, Y0 + 1.12, -1.42, 32, 9, .27, 30, .9], [9.32, .35, Y0 + 1.12, -1.4, 26, 8, .19, 28, .9], [9.5, .35, Y0 + 1.2, -1.392, 18, 5, .085, 28, .95], [9.6, .35, Y0 + 1.075, -1.392, 12, 9, .088, 28, .95], [9.68, .35, Y0 + 1.022, -1.392, 6, 13, .1, 28, .95], [9.82, .35, Y0 + 1.02, -1.392, -4, 18, .145, 28, .95], [9.97, .35, Y0 + 1.0, -1.392, -8, 27, .2, 28, .9],
  [10.08, .2, Y0 + 1.25, -.9, 22, 20, 1.25, 32, .8], [10.36, -.1, Y0 + 1.58, -.1, 45, 35.264, 3.9, 14, 1], [10.86, -.1, Y0 + 1.58, -.1, 45, 35.264, 3.65, 9, 1],
  [11.08, 0, Y0 + 3.4, 0, 52, 26, 8.5, 16, .7], [11.36, 0, 17, 0, 38, 5, 5.4, 26, .5], [12, 0, 17.4, 0, -28, 1, 5, 28, .3],
];
const prepara = K => { K = K.map(k => { k = [...k]; if (k.length < 10) k.push(0); k[6] = Math.log(k[6]); return k; }); const n = K.length, D = K.map((k, i) => k.map((_, c) => { if (c === 0 || i === 0 || i === n - 1) return 0; const a = K[i - 1], b = K[i + 1], h0 = k[0] - a[0], h1 = b[0] - k[0], s0 = (k[c] - a[c]) / h0, s1 = (b[c] - k[c]) / h1; return s0 * s1 <= 0 ? 0 : 3 * (h0 + h1) / ((2 * h1 + h0) / s0 + (h1 + 2 * h0) / s1); })); return { K, D }; };
const TR = [prepara(prima), prepara(dopo)];
export const TAGLIO = 6.09;
export const inquadra = T => {
  const { K, D } = TR[T < TAGLIO ? 0 : 1]; T = clamp(T, K[0][0], K[K.length - 1][0]); let i = 0; while (i < K.length - 2 && T > K[i + 1][0]) i++;
  const a = K[i], b = K[i + 1], h = b[0] - a[0], t = (T - a[0]) / h, t2 = t * t, t3 = t2 * t;
  const v = a.map((_, c) => (2 * t3 - 3 * t2 + 1) * a[c] + (t3 - 2 * t2 + t) * h * D[i][c] + (-2 * t3 + 3 * t2) * b[c] + (t3 - t2) * h * D[i + 1][c]);
  v[6] = Math.exp(v[6]); if (T >= TAGLIO && v[9] > 1e-4) { const p = van(T); for (let c = 0; c < 3; c++) v[1 + c] += p[c] * v[9]; } return v;
};

/* atmosfera: T, cielo alto, orizzonte (= nebbia), nebbia da, a, sole, colore del sole, luce diffusa, riflessi, esposizione, finestre accese */
const ATM = [
  [0, '#081224', '#14284c', 9, 34, 1.9, '#fff0d8', .5, .95, 1, 0], [1, '#081224', '#0c1b36', 12, 40, 1.8, '#fff0d8', .5, .9, 1, 0], [1.2, '#0a1733', '#0a1733', 18, 46, 1.6, '#fff0d8', .5, .8, 1, 0],
  [2.1, '#0a1733', '#102142', 7, 30, 1.7, '#ffe9cc', .7, .95, 1.05, 0], [5.3, '#0e1c37', '#2d3b56', 8, 30, 1.8, '#ffe4bf', .8, .95, 1.05, 0], [6.0, '#9c7643', '#dcae72', 4, 26, 2.2, '#ffd29a', 1, 1, 1.05, 0],
  // l'ora blu: cielo profondo, finestre e luminarie accese
  [6.1, '#0f2258', '#7a628f', 24, 125, 1.7, '#ffb07c', .8, .4, 1.04, 3], [6.7, '#0c1c4a', '#3a4684', 24, 120, 1.55, '#ffbd90', .85, .42, 1.04, 3.6], [7.2, '#0b1a42', '#25346a', 24, 105, 1.3, '#ffd9b4', .8, .48, 1, 3.4], [7.9, '#0b1939', '#22305a', 22, 90, 1.8, '#ffdcb6', .65, .66, 1, 2.8],
  [8.6, '#0b1734', '#1c294a', 20, 80, 1.55, '#ffd9b0', .6, .66, 1, 2.6], [9.2, '#0b1836', '#1d2b4e', 22, 85, 1.35, '#ffe2bd', .6, .85, 1, 2.4], [10.1, '#0a1733', '#16254a', 14, 46, 1.2, '#ffe0b8', .6, .66, 1.02, 2.4],
  [10.32, '#0a1530', '#112241', 28, 46, 1.3, '#ffe3c0', .65, .68, 1.05, 0], [10.9, '#081224', '#0f2040', 60, 90, 1.35, '#ffe3c0', .65, .7, 1.05, 0], [11.3, '#070e1c', '#0f2040', 40, 130, 1.8, '#fff0d8', .5, .9, 1, 0], [12, '#070e1c', '#14284c', 40, 130, 1.9, '#fff0d8', .5, .95, 1, 0],
].map(r => r.map((v, i) => (i === 1 || i === 2 || i === 6 ? spec(v) : v)));
const out = ATM[0].map(v => (v.isColor ? v.clone() : v));
export const atmosfera = T => { let i = 0; while (i < ATM.length - 2 && T > ATM[i + 1][0]) i++; const a = ATM[i], b = ATM[i + 1], k = liscio(seg(T, a[0], b[0])); a.forEach((v, c) => { if (v.isColor) out[c].lerpColors(v, b[c], k); else out[c] = mix(v, b[c], k); }); return out; };
/* dove sono bersaglio e telecamera a un dato T: serve al paese per lasciare libera la visuale */
export const vista = T => { const [, x, y, z, az, el, s, fov] = inquadra(T), d = s / Math.tan(fov * Math.PI / 360), a = az * Math.PI / 180, e = el * Math.PI / 180; return [{ x, y, z }, { x: x + Math.sin(a) * Math.cos(e) * d, y: y + Math.sin(e) * d, z: z + Math.cos(a) * Math.cos(e) * d }]; };
export { Y0 };
