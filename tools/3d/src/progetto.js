/* Il progetto: la pianta si disegna sul foglio, poi le linee si alzano e diventano una stanza */
import { THREE, V, Tratti, oro, ottone, dipinta, seg, liscio, tintaUnita, COL, mix } from './base.js';

export const faiProgetto = () => {
  const g = new THREE.Group(), L = 1.7, H = 3.4, S = [];
  const linea = (a, b, da, a1, r) => S.push({ a, b, da, a1, r });
  const giro = (pts, da, a1, r) => pts.slice(1).forEach((p, i) => { const k = (a1 - da) / (pts.length - 1); linea(pts[i], p, da + k * i, da + k * (i + 1), r); });
  const rett = (x0, z0, x1, z1, y, da, a1, r) => giro([V(x0, y, z0), V(x1, y, z0), V(x1, y, z1), V(x0, y, z1), V(x0, y, z0)], da, a1, r);
  const ovale = (cx, cz, a, b, y, da, a1, n = 36, r) => giro(Array.from({ length: n + 1 }, (_, i) => V(cx + Math.cos(i / n * 6.2832) * a, y, cz + Math.sin(i / n * 6.2832) * b)), da, a1, r);
  // pianta: muri, misure, arredi
  rett(-L, -L, L, L, 0, 0, .2, 1.7); rett(-L - .16, -L - .16, L + .16, L + .16, 0, .03, .22);
  [[V(-L, 0, L + .75), V(L, 0, L + .75)], [V(L + .75, 0, L), V(L + .75, 0, -L)]].forEach(([a, b]) => { linea(a, b, .12, .26, .7); });
  [-L, L].forEach(q => { linea(V(q, 0, L + .6), V(q, 0, L + .9), .22, .27, .7); linea(V(L + .6, 0, q), V(L + .9, 0, q), .22, .27, .7); });
  rett(-.4, -L, 1.1, -L + .52, 0, .2, .32); ovale(.35, -L + .27, .22, .2, 0, .28, .38, 24);
  ovale(-1.1, .3, .4, .85, 0, .22, .36); ovale(-1.1, .3, .31, .74, 0, .26, .4);
  giro(Array.from({ length: 13 }, (_, i) => V(L - 1 + Math.cos(i / 12 * 1.5708) * .95, 0, L - Math.sin(i / 12 * 1.5708) * .95)), .3, .42, .7); linea(V(L - 1, 0, L), V(L - 1, 0, L - .95), .3, .4, .8);
  for (let i = 1; i < 8; i++) { const q = -L + i * .425; linea(V(q, 0, -L), V(q, 0, L), .3 + i * .012, .44 + i * .012, .3); linea(V(-L, 0, q), V(L, 0, q), .34 + i * .012, .48 + i * .012, .3); }
  // alzato: spigoli, fasce di piastrelle, vasca, mobile, specchio, lampada
  [[-L, -L], [L, -L], [-L, L], [L, L]].forEach(([x, z], i) => linea(V(x, 0, z), V(x, H, z), .5 + i * .02, .72 + i * .02, 1.7));
  rett(-L, -L, L, L, H, .7, .92, 1.7);
  for (let i = 1; i < 4; i++) { const y = i * .85; linea(V(-L, y, L), V(-L, y, -L), .56 + i * .03, .74 + i * .03, .35); linea(V(-L, y, -L), V(L, y, -L), .6 + i * .03, .78 + i * .03, .35); }
  for (let i = 1; i < 8; i++) { const q = -L + i * .425; linea(V(q, 0, -L), V(q, H, -L), .56 + i * .012, .8 + i * .012, .3); linea(V(-L, 0, q), V(-L, H, q), .58 + i * .012, .82 + i * .012, .3); }
  [.2, .4, .58].forEach((y, k) => ovale(-1.1, .3, .33 + k * .035, .74 + k * .055, y, .62 + k * .05, .78 + k * .05));
  for (let i = 0; i < 12; i++) { const a = i / 12 * 6.2832; linea(V(-1.1 + Math.cos(a) * .31, 0, .3 + Math.sin(a) * .72), V(-1.1 + Math.cos(a) * .4, .58, .3 + Math.sin(a) * .85), .62 + i * .01, .8 + i * .01, .6); }
  rett(-.4, -L, 1.1, -L + .52, .42, .64, .78); rett(-.4, -L, 1.1, -L + .52, .84, .7, .84);
  [[-.4, 0], [1.1, 0], [-.4, .52], [1.1, .52]].forEach(([x, z]) => linea(V(x, .42, -L + z), V(x, .84, -L + z), .68, .8));
  giro(Array.from({ length: 41 }, (_, i) => V(.35 + Math.cos(i / 40 * 6.2832) * .5, 1.75 + Math.sin(i / 40 * 6.2832) * .5, -L + .03)), .74, .92, 1.2);
  linea(V(-1, H, -.9), V(-1, 2.2, -.9), .8, .92, .8); ovale(-1, -.9, .14, .14, 2.08, .88, .98, 20); 
  const tratti = new Tratti(S, .0105); g.add(tratti.mesh);

  // foglio con quadrettatura
  const carta = dipinta(1024, 1024, (x, w) => {
    x.fillStyle = '#0e2145'; x.fillRect(0, 0, w, w);
    for (let i = 0; i <= 64; i++) { x.strokeStyle = i % 8 ? 'rgba(207,169,104,.07)' : 'rgba(207,169,104,.2)'; x.lineWidth = i % 8 ? 1 : 1.6; x.beginPath(); x.moveTo(i * 16, 0); x.lineTo(i * 16, w); x.moveTo(0, i * 16); x.lineTo(w, i * 16); x.stroke(); }
    const v = x.createRadialGradient(w / 2, w / 2, w * .18, w / 2, w / 2, w * .52); v.addColorStop(0, 'rgba(10,23,51,0)'); v.addColorStop(1, 'rgba(10,23,51,1)'); x.fillStyle = v; x.fillRect(0, 0, w, w);
  });
  const foglio = new THREE.Mesh(new THREE.PlaneGeometry(17, 17), new THREE.MeshBasicMaterial({ map: carta, toneMapped: false })); foglio.rotation.x = -Math.PI / 2; foglio.position.y = -.015; g.add(foglio);

  // pareti di vetro che salgono
  const vetro = new THREE.MeshBasicMaterial({ color: '#5374b1', transparent: true, opacity: 0, side: THREE.DoubleSide, depthWrite: false });
  const parete = (w, x, z, ry) => { const p = new THREE.PlaneGeometry(w, 1); p.translate(0, .5, 0); const m = new THREE.Mesh(p, vetro); m.position.set(x, 0, z); m.rotation.y = ry; g.add(m); return m; };
  const pareti = [parete(L * 2, 0, -L, 0), parete(L * 2, -L, 0, Math.PI / 2)];

  // la matita in ottone segue il tratto
  const matita = new THREE.Group();
  const punta = new THREE.Mesh(new THREE.ConeGeometry(.045, .16, 6), tintaUnita('#d8b98c', .7)); punta.rotation.x = Math.PI; punta.position.y = .08;
  const mina = new THREE.Mesh(new THREE.ConeGeometry(.014, .05, 6), tintaUnita('#1c1c1c', .4)); mina.rotation.x = Math.PI; mina.position.y = .025;
  const fusto = new THREE.Mesh(new THREE.CylinderGeometry(.045, .045, 1.5, 6), ottone); fusto.position.y = .91;
  matita.add(punta, mina, fusto); matita.rotation.set(.32, 0, -.62); g.add(matita);
  const guida = S.filter(s => s.a.y === 0 && s.b.y === 0 && s.da < .4).sort((a, b) => a.da - b.da), pm = V(0, 0, 0), pv = V(0, 0, 0);
  g.scale.setScalar(1.5);
  return {
    g,
    muovi(u, t) {
      tratti.disegna(u);
      const k = liscio(seg(u, .52, .86)); pareti.forEach(p => { p.scale.y = Math.max(.001, H * k); }); vetro.opacity = .2 * k;
      // media dei tratti in corso: la matita scivola invece di saltare
      let somma = 0; pm.set(0, 0, 0);
      for (const s of guida) { const c = (s.da + s.a1) / 2, p = Math.exp(-(((u - c) / .02) ** 2)); if (p > 1e-4) { pv.lerpVectors(s.a, s.b, seg(u, s.da, s.a1)); pm.addScaledVector(pv, p); somma += p; } }
      if (somma > 0) matita.position.copy(pm.multiplyScalar(1 / somma));
      const via = liscio(seg(u, .44, .6)); matita.position.y = via * 3.2 + (.012 + .012 * Math.sin(t * 2.2)) ; matita.visible = via < 1 && u > 0;
    },
  };
};
