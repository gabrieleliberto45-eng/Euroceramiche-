/* Il paese: un plastico di Niscemi al tramonto, attraversato dal furgone delle consegne */
import { THREE, V, RoundedBoxGeometry, ottone, tintaUnita, dipinta, caso, mix, clamp, pietra } from './base.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(), Y = V(0, 1, 0);
const colora = (geo, hex) => { geo = geo.index ? geo.toNonIndexed() : geo; geo.deleteAttribute('uv'); const c = new THREE.Color(hex), n = geo.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) a.set([c.r, c.g, c.b], i * 3); geo.setAttribute('color', new THREE.BufferAttribute(a, 3)); return geo; };
const scatola = (w, h, d, x, y, z, hex) => colora(new THREE.BoxGeometry(w, h, d).translate(x, y, z), hex);
const falda = (w, d, h, y, hex) => { const s = new THREE.Shape(); s.moveTo(-w / 2 - .15, 0); s.lineTo(0, h); s.lineTo(w / 2 + .15, 0); s.closePath(); return colora(new THREE.ExtrudeGeometry(s, { depth: d + .3, bevelEnabled: false }).translate(0, y, -d / 2 - .15), hex); };

export const strada = new THREE.CatmullRomCurve3([V(-58, 0, 26), V(-44, 0, 34), V(-28, 0, 31), V(-14, 0, 22), V(0, 0, 20), V(12, 0, 19), V(18.6, 0, 12.5), V(18, 0, 5.5), V(14, 0, 1.2), V(9.6, 0, -.6)], false, 'centripetal');

const faiFurgone = () => {
  const g = new THREE.Group(), smalto = tintaUnita('#2450a3', .26), vetri = tintaUnita('#0b111b', .08), nero = tintaUnita('#161616', .7);
  const p = new THREE.Shape(); p.moveTo(-2.55, .42); p.lineTo(-2.55, 2.3); p.quadraticCurveTo(-2.55, 2.55, -2.3, 2.55); p.lineTo(1.05, 2.55); p.quadraticCurveTo(1.35, 2.55, 1.5, 2.3); p.lineTo(2.02, 1.45); p.lineTo(2.55, 1.25); p.quadraticCurveTo(2.72, 1.18, 2.72, .95); p.lineTo(2.72, .42); p.closePath();
  const cassa = new THREE.Mesh(new THREE.ExtrudeGeometry(p, { depth: 1.72, bevelEnabled: true, bevelSize: .1, bevelThickness: .12, bevelSegments: 4, curveSegments: 10 }).translate(0, 0, -.86), smalto); cassa.castShadow = true; g.add(cassa);
  // vetri: parabrezza e finestrini
  const v = new THREE.Shape(); v.moveTo(.62, 1.5); v.lineTo(.62, 2.25); v.lineTo(1.24, 2.25); v.lineTo(1.72, 1.5); v.closePath();
  [-1, 1].forEach(l => { const m = new THREE.Mesh(new THREE.ShapeGeometry(v), vetri); m.position.z = l * .987; if (l < 0) m.material = vetri.clone(), m.material.side = THREE.BackSide; g.add(m); });
  const par = new THREE.Mesh(new THREE.PlaneGeometry(1.6, .86), vetri); par.position.set(1.885, 1.9, 0); par.rotation.set(0, Math.PI / 2, 0); par.rotateX(-.55); g.add(par);
  const fascia = new THREE.Mesh(new THREE.BoxGeometry(5.1, .035, 1.99), ottone); fascia.position.set(-.02, .78, 0); g.add(fascia);
  const logo = dipinta(1024, 384, (x, w, h) => {
    x.strokeStyle = '#d9b473'; x.lineWidth = 11; x.lineJoin = 'round'; const c = (X, Y) => [172 + X * 11.5, h / 2 + Y * 11.5];
    x.beginPath(); [[0, -9.5], [8.5, -4.75], [8.5, 4.75], [0, 9.5], [-8.5, 4.75], [-8.5, -4.75]].forEach((q, i) => x[i ? 'lineTo' : 'moveTo'](...c(...q))); x.closePath(); x.moveTo(...c(-8.5, -4.75)); x.lineTo(...c(0, 0)); x.lineTo(...c(8.5, -4.75)); x.moveTo(...c(0, 0)); x.lineTo(...c(0, 9.5)); x.stroke();
    x.fillStyle = '#f0ece4'; x.font = '700 74px "Hanken Grotesk", Arial, sans-serif'; x.letterSpacing = '7px'; x.fillText('EUROCERAMICHE', 318, 194, 680); x.fillStyle = '#d9b473'; x.letterSpacing = '0px'; x.font = 'italic 48px "Hanken Grotesk", Arial, sans-serif'; x.fillText('progettare insieme', 320, 262);
  });
  [-1, 1].forEach(l => { const m = new THREE.Mesh(new THREE.PlaneGeometry(2.7, 1.01), new THREE.MeshStandardMaterial({ map: logo, transparent: true, roughness: .4, emissive: '#ffffff', emissiveMap: logo, emissiveIntensity: .35 })); m.position.set(-.98, 1.62, l * .992); if (l < 0) m.rotation.y = Math.PI; g.add(m); });
  const ruote = []; const rg = new THREE.CylinderGeometry(.4, .4, .26, 28).rotateX(Math.PI / 2), cg = new THREE.CylinderGeometry(.2, .2, .28, 6).rotateX(Math.PI / 2);
  [[-1.55, .86], [1.75, .86], [-1.55, -.86], [1.75, -.86]].forEach(([x, z]) => { const r = new THREE.Group(); const a = new THREE.Mesh(rg, nero); a.castShadow = true; r.add(a, new THREE.Mesh(cg, ottone)); r.position.set(x, .4, z); g.add(r); ruote.push(r); });
  const fari = new THREE.MeshBasicMaterial({ color: '#ffe9bf', toneMapped: false });
  [-.68, .68].forEach(z => { const f = new THREE.Mesh(new RoundedBoxGeometry(.06, .2, .34, 2, .025), fari); f.position.set(2.82, .98, z); g.add(f); });
  // luce dei fari sull'asfalto
  const alone = dipinta(256, 128, (x, w, h) => { const l = x.createRadialGradient(40, h / 2, 4, 90, h / 2, 150); l.addColorStop(0, 'rgba(255,214,140,.95)'); l.addColorStop(.35, 'rgba(255,205,130,.4)'); l.addColorStop(1, 'rgba(255,200,120,0)'); x.fillStyle = l; x.beginPath(); x.moveTo(0, h * .3); x.lineTo(w, 0); x.lineTo(w, h); x.lineTo(0, h * .7); x.filter = 'blur(8px)'; x.fill(); });
  const fascio = new THREE.Mesh(new THREE.PlaneGeometry(8, 4.2).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: alone, transparent: true, opacity: .55, depthWrite: false, blending: THREE.AdditiveBlending })); fascio.position.set(6.6, .02, 0); g.add(fascio);
  return { g, ruote, fascio };
};

/* vista(T) → [bersaglio, telecamera]: niente case o alberi fra l'obiettivo e il furgone */
export const faiPaese = vista => {
  const linee = Array.from({ length: 26 }, (_, i) => vista(6.16 + i * .036)), libera = (x, z, raggio, alto) => linee.every(([a, b]) => { const dx = b.x - a.x, dz = b.z - a.z, k = clamp(((x - a.x) * dx + (z - a.z) * dz) / (dx * dx + dz * dz)), l = Math.hypot(a.x + dx * k - x, a.z + dz * k - z); return l > raggio || a.y + (b.y - a.y) * k > alto; });
  const g = new THREE.Group();
  const terra = new THREE.Mesh(new THREE.CircleGeometry(190, 64), tintaUnita('#8089ab', .97)); { const t = pietra('cemento').clone(); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(34, 34); terra.material.map = t; } terra.rotation.x = -Math.PI / 2; terra.position.y = -.06; terra.receiveShadow = true; g.add(terra);
  // colline
  const coll = tintaUnita('#2c3856', 1);
  for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283 + caso(i) * .3, r = 120 + caso(i, 1) * 40, m = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 14), coll); m.scale.set(34 + caso(i, 2) * 24, 9 + caso(i, 3) * 13, 34 + caso(i, 4) * 20); m.position.set(Math.cos(a) * r, -3, Math.sin(a) * r); g.add(m); }
  // strada
  const nastro = (curva, largo, y, mat, n = 160) => { const P = curva.getSpacedPoints(n), pos = [], idx = []; P.forEach((p, i) => { const t = curva.getTangentAt(i / n), nx = -t.z, nz = t.x, l = Math.hypot(nx, nz); pos.push(p.x + nx / l * largo, y, p.z + nz / l * largo, p.x - nx / l * largo, y, p.z - nz / l * largo); if (i < n) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); }); const b = new THREE.BufferGeometry(); b.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); b.setIndex(idx); b.computeVertexNormals(); const m = new THREE.Mesh(b, mat); m.material.side = THREE.DoubleSide; m.receiveShadow = true; g.add(m); };
  nastro(strada, 2.35, -.02, tintaUnita('#8b8069', .9)); nastro(strada, 1.95, -.005, tintaUnita('#35342f', .75));
  const via2 = new THREE.CatmullRomCurve3([V(-34, 0, 70), V(-30, 0, 31), V(-27, 0, 4), V(-22, 0, -30), V(-20, 0, -80)]); nastro(via2, 1.7, -.022, tintaUnita('#3d3b35', .85), 90);

  // case: tre tipi, ripetuti
  const intonaci = ['#efe4cf', '#ead4b2', '#e6c9a8', '#f0e9da', '#dcc4a4', '#e9d9bd'], tipi = [
    [scatola(5, 4.2, 6, 0, 2.1, 0, '#ffffff'), falda(5, 6, 1.35, 4.2, '#c0714a'), scatola(.6, 1, .6, 1.3, 5.2, 1.4, '#e6dcc9')],
    [scatola(5.4, 6.4, 5.4, 0, 3.2, 0, '#ffffff'), scatola(5.7, .22, 5.7, 0, 6.5, 0, '#e4d8c2'), scatola(2.2, 1.7, 2.4, -1, 7.4, -1, '#f4ecdc'), scatola(2.5, .16, 2.7, -1, 8.3, -1, '#c0714a')],
    [scatola(7, 3.3, 5, 0, 1.65, 0, '#ffffff'), scatola(3.6, 2.9, 5, -1.7, 4.7, 0, '#ffffff'), falda(3.6, 5, 1.05, 6.15, '#b8683f').translate(-1.7, 0, 0), scatola(3.6, .5, .12, 1.8, 3.55, 2.44, '#e4d8c2')],
  ].map(p => mergeGeometries(p.map(x => { x.deleteAttribute('normal'); x.computeVertexNormals(); return x; })));
  const fin = (l) => mergeGeometries(l.map(([x, y, z, ry]) => new THREE.BoxGeometry(.72, 1.05, .08).rotateY(ry).translate(x, y, z)));
  const q = Math.PI / 2, finestre = [
    fin([[-1.2, 1.6, 3.01, 0], [1.2, 1.6, 3.01, 0], [-1.2, 3.2, 3.01, 0], [1.2, 3.2, 3.01, 0], [2.51, 3.1, -1.5, q], [2.51, 3.1, 1.5, q], [2.51, 1.5, 0, q], [-2.51, 3.1, -1.5, q], [-2.51, 3.1, 1.5, q], [-1.2, 3.1, -3.01, 0], [1.2, 3.1, -3.01, 0]]),
    fin([[-1.5, 1.6, 2.71, 0], [1.5, 1.6, 2.71, 0], [-1.5, 3.5, 2.71, 0], [0, 3.5, 2.71, 0], [1.5, 3.5, 2.71, 0], [-1.5, 5.3, 2.71, 0], [1.5, 5.3, 2.71, 0], [2.71, 5.2, -1.4, q], [2.71, 5.2, 1.4, q], [2.71, 3.4, 0, q], [2.71, 1.6, 1.4, q], [-2.71, 5.2, -1.4, q], [-2.71, 3.4, 1.4, q], [0, 5.2, -2.71, 0], [1.5, 3.4, -2.71, 0]]),
    fin([[-2.2, 1.5, 2.51, 0], [.6, 1.5, 2.51, 0], [2.4, 1.5, 2.51, 0], [-2.6, 4.7, 2.51, 0], [-.9, 4.7, 2.51, 0], [3.51, 1.7, 0, q], [.11, 4.8, 0, q], [-3.51, 4.7, 1, q], [-3.51, 1.7, -1, q], [-1.7, 4.7, -2.51, 0]]),
  ];
  const posti = [[], [], []], pista = strada.getSpacedPoints(90), pista2 = via2.getSpacedPoints(50), chiesa = V(-37, 0, -6);
  for (let ix = -9; ix <= 9; ix++) for (let iz = -9; iz <= 9; iz++) {
    const n = (ix + 20) * 50 + iz, x = ix * 9.2 + (caso(n) - .5) * 2.6, z = iz * 8.8 + (caso(n, 1) - .5) * 2.4, r = Math.hypot(x, z);
    if (r > 78 || r < 11.5 || caso(n, 2) < .1 + r / 260) continue;
    const ang = Math.atan2(x, z) * 180 / Math.PI; if (ang > 4 && ang < 86 && r < 52) continue;                   // campo libero davanti alla stanza
    if (pista.some(p => Math.hypot(p.x - x, p.z - z) < 6.4) || pista2.some(p => Math.hypot(p.x - x, p.z - z) < 5.8) || !libera(x, z, 6.4, 10.5) || chiesa.distanceTo(V(x, 0, z)) < 13) continue;
    posti[Math.floor(caso(n, 3) * 3)].push([x, z, Math.round(caso(n, 4) * 3) * q + (caso(n, 5) - .5) * .14, .86 + caso(n, 6) * .3, n]);
  }
  const luciCase = new THREE.MeshStandardMaterial({ color: '#4a4338', roughness: .25, emissive: '#ffc873', emissiveIntensity: 0 });
  posti.forEach((l, i) => {
    const c = new THREE.InstancedMesh(tipi[i], new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .92 }), l.length), f = new THREE.InstancedMesh(finestre[i], luciCase, l.length); c.castShadow = c.receiveShadow = true;
    l.forEach(([x, z, r, s, n], k) => { _m.compose(V(x, 0, z), _q.setFromAxisAngle(Y, r), _s.set(s, s, s)); c.setMatrixAt(k, _m); f.setMatrixAt(k, _m); c.setColorAt(k, new THREE.Color(intonaci[Math.floor(caso(n, 7) * intonaci.length)])); f.setColorAt(k, new THREE.Color().setScalar(caso(n, 8) > .3 ? 1 : .35)); });
    c.frustumCulled = f.frustumCulled = false; g.add(c, f);
  });
  // chiesa madre con cupola
  const ch = mergeGeometries([scatola(9, 9, 15, 0, 4.5, 0, '#efe2c8'), falda(9, 15, 2, 9, '#c0714a'), scatola(10, 11.4, 1.2, 0, 5.7, 7.6, '#f4ead6'), scatola(4, 1.6, 1.1, 0, 12.1, 7.6, '#f4ead6'), scatola(3, 17, 3, 5.6, 8.5, 6.4, '#ecdfc6'), scatola(3.4, .4, 3.4, 5.6, 13, 6.4, '#d9c7a4'), scatola(3.4, .4, 3.4, 5.6, 17, 6.4, '#d9c7a4'),
    colora(new THREE.CylinderGeometry(3.2, 3.2, 3, 24).translate(0, 11.4, -3), '#efe2c8'), colora(new THREE.SphereGeometry(3.3, 28, 14, 0, 6.2832, 0, 1.5708).translate(0, 12.9, -3), '#3d6bb5'), colora(new THREE.CylinderGeometry(.5, .5, 1.2, 12).translate(0, 16.6, -3), '#efe2c8'), colora(new THREE.ConeGeometry(2, 2.6, 4).rotateY(q / 2).translate(5.6, 18.5, 6.4), '#3d6bb5')].map(x => { x.deleteAttribute('normal'); x.computeVertexNormals(); return x; }));
  const cm = new THREE.Mesh(ch, new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .9 })); cm.position.copy(chiesa); cm.rotation.y = .75; cm.castShadow = cm.receiveShadow = true; g.add(cm);
  // alberi
  const alb = (geo, col, n, k, alto) => { const m = new THREE.InstancedMesh(geo, tintaUnita(col, .95, { flatShading: false }), n); let c = 0; for (let i = 0; c < n && i < n * 12; i++) { const a = caso(i, k) * 6.283, r = 9 + caso(i, k + 1) ** .7 * 92, x = Math.cos(a) * r, z = Math.sin(a) * r, d = Math.atan2(x, z) * 180 / Math.PI; if ((alto && d > 2 && d < 88 && r < 50) || pista.some(p => Math.hypot(p.x - x, p.z - z) < 3.8) || !libera(x, z, 3.4, 7) || posti.flat().some(p => Math.hypot(p[0] - x, p[1] - z) < 4.6) || chiesa.distanceTo(V(x, 0, z)) < 10) continue; const s = .7 + caso(i, k + 2) * .7; _m.compose(V(x, 0, z), _q.setFromAxisAngle(Y, a), _s.set(s, s * (.9 + caso(i, k + 3) * .3), s)); m.setMatrixAt(c++, _m); } m.count = c; m.castShadow = true; m.frustumCulled = false; g.add(m); };
  alb(mergeGeometries([...Array.from({ length: 9 }, (_, i) => { const a = i * 2.4, r = i ? .42 + caso(i, 71) * .5 : 0; return new THREE.IcosahedronGeometry(.5 + caso(i, 72) * .34, 1).translate(Math.cos(a) * r, 1.75 + caso(i, 73) * .85, Math.sin(a) * r); }), new THREE.CylinderGeometry(.1, .18, 1.6, 7).translate(0, .7, 0).toNonIndexed()]), '#6d7468', 130, 11, false);
  alb(new THREE.LatheGeometry([[0, 0], [.5, .25], [.78, 1.6], [.62, 3.8], [.26, 5.8], [0, 6.8]].map(p => new THREE.Vector2(...p)), 12), '#1d2b45', 64, 31, true);

  // luminarie: archi di lampadine sulla strada, come nelle feste di paese
  const lampi = [], fili = [], colL = ['#ffc65e', '#ffe7b8', '#7fb0ff'];
  for (let i = 0; i < 7; i++) {
    const u = .25 + i * .068, p = strada.getPointAt(u), tg = strada.getTangentAt(u), nx = -tg.z, nz = tg.x, r = 3.1, P = (a, k, y0 = 0) => V(p.x + nx * Math.cos(a) * r * k, 3.1 + y0 + Math.sin(a) * r * .82 * k, p.z + nz * Math.cos(a) * r * k);
    [-1, 1].forEach(l => fili.push(new THREE.CylinderGeometry(.045, .06, 3.2, 6).translate(p.x + nx * r * l, 1.55, p.z + nz * r * l)));
    [[1, 26, 0], [.8, 21, 1], [.6, 15, 2]].forEach(([k, n, c]) => { for (let j = 0; j <= n; j++) lampi.push([P(j / n * Math.PI, k), c, .072]); fili.push(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(Array.from({ length: 17 }, (_, j) => P(j / 16 * Math.PI, k))), 24, .014, 4)); });
    for (let j = 1; j < 10; j++) { const a = j / 10 * Math.PI; lampi.push([P(a, 1.13 + .06 * (j % 2)), j % 2 ? 0 : 1, .1]); }
  }
  const lum = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 8, 6), new THREE.MeshBasicMaterial({ toneMapped: false, fog: false }), lampi.length); lampi.forEach(([p, c, s], i) => { lum.setMatrixAt(i, _m.compose(p, _q.identity(), _s.setScalar(s))); lum.setColorAt(i, new THREE.Color(colL[c])); }); lum.frustumCulled = false; g.add(lum);
  g.add(new THREE.Mesh(mergeGeometries(fili.map(f => { f.deleteAttribute('uv'); return f; })), tintaUnita('#4a4334', .8)));

  const furgone = faiFurgone(); g.add(furgone.g); const p1 = V(0, 0, 0), t1 = V(0, 0, 0), lung = strada.getLength();
  return {
    g, luciCase, furgone,
    muovi(u, t) {
      const k = clamp(u, 0, .9999); strada.getPointAt(k, p1); strada.getTangentAt(k, t1);
      furgone.g.position.set(p1.x, Math.sin(t * 5) * .006, p1.z); furgone.g.rotation.y = Math.atan2(-t1.z, t1.x); furgone.ruote.forEach(r => { r.rotation.z = -k * lung / .4; });
    },
  };
};
