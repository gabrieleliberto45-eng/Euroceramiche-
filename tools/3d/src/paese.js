/* Il paese: un plastico di Niscemi al tramonto, attraversato dal furgone delle consegne */
import { THREE, V, RoundedBoxGeometry, ottone, tintaUnita, dipinta, caso, mix, clamp, pietra } from './base.js';
import { mergeGeometries } from 'three/examples/jsm/utils/BufferGeometryUtils.js';

const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _s = new THREE.Vector3(), Y = V(0, 1, 0);
const colora = (geo, hex) => { geo = geo.index ? geo.toNonIndexed() : geo; geo.deleteAttribute('uv'); const c = new THREE.Color(hex), n = geo.attributes.position.count, a = new Float32Array(n * 3); for (let i = 0; i < n; i++) a.set([c.r, c.g, c.b], i * 3); geo.setAttribute('color', new THREE.BufferAttribute(a, 3)); return geo; };
const scatola = (w, h, d, x, y, z, hex) => colora(new THREE.BoxGeometry(w, h, d).translate(x, y, z), hex);
const falda = (w, d, h, y, hex) => { const s = new THREE.Shape(); s.moveTo(-w / 2 - .15, 0); s.lineTo(0, h); s.lineTo(w / 2 + .15, 0); s.closePath(); return colora(new THREE.ExtrudeGeometry(s, { depth: d + .3, bevelEnabled: false }).translate(0, y, -d / 2 - .15), hex); };

/* dettagli calcolati dalla posizione, non da immagini: restano nitidi a qualunque distanza */
const RUMORE = `float ru(vec3 p){ return fract(sin(dot(p, vec3(12.98, 78.23, 37.72))) * 43758.5); } float mo(vec3 p){ vec3 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(mix(ru(i), ru(i + vec3(1,0,0)), f.x), mix(ru(i + vec3(0,1,0)), ru(i + vec3(1,1,0)), f.x), f.y), mix(mix(ru(i + vec3(0,0,1)), ru(i + vec3(1,0,1)), f.x), mix(ru(i + vec3(0,1,1)), ru(i + vec3(1,1,1)), f.x), f.y), f.z); }`;
const dettaglia = (mat, corpo) => { mat.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vPo;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvPo = position;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vPo; ' + RUMORE).replace('#include <color_fragment>', '#include <color_fragment>\n' + corpo); }; mat.customProgramCacheKey = () => corpo; return mat; };
const MURI = `float tetto = step(vColor.g * 2.2, vColor.r), da = fwidth(vPo.z) + fwidth(vPo.x);
  if (tetto > .5) { float k = 1. - smoothstep(.1, .42, da), z = vPo.z / .3, x = abs(vPo.x) / .46, fz = fract(z), fx = fract(x); vec3 id = vec3(floor(z), floor(x), 1.); diffuseColor.rgb *= mix(.92, (.5 + .72 * sin(3.1416 * fz)) * mix(.55, 1., smoothstep(0., .16, fx)) * (.78 + .42 * ru(id)), k); }
  else { float n = mo(vPo * 1.7) * .6 + mo(vPo * 6.) * .3 + mo(vPo * 24.) * .1; diffuseColor.rgb *= (.8 + n * .34) * mix(.66, 1., smoothstep(0., 1.1, vPo.y + n * .5)); diffuseColor.rgb = mix(diffuseColor.rgb, diffuseColor.rgb * vec3(.82, .72, .6), smoothstep(.62, .8, mo(vPo * vec3(3., .35, 3.) + 9.)) * .5); }`;
// basolato: lastre di pietra sfalsate, con fughe scure e toni diversi
const PIAZZA = `vec2 g = vPo.xy / vec2(1.25, .62), dd = fwidth(g); g.x += .5 * mod(floor(g.y), 2.) + .18 * ru(vec3(floor(g.y), 1., 1.)); vec2 id = floor(g), f = fract(g); float k = 1. - smoothstep(.1, .34, max(dd.x, dd.y)); vec2 bo = min(f, 1. - f) * vec2(1.25, .62); float fu = smoothstep(0., .03 + dd.y * .75, min(bo.x, bo.y));
  float n = mo(vPo * 1.1) * .5 + mo(vPo * 7.) * .3 + mo(vPo * 31.) * .2; diffuseColor.rgb = mix(vec3(.4, .36, .32), vec3(.56, .52, .47), n) * mix(1., (.74 + .46 * ru(vec3(id, 3.))) * mix(mix(.62, .36, k), 1., fu), k) * (.78 + .4 * mo(vPo * .16));`;
const SUOLO = `float n = mo(vPo * 2.3) * .45 + mo(vPo * 9.) * .3 + mo(vPo * 38.) * .25; diffuseColor.rgb *= .72 + n * .55;`;

export const strada = new THREE.CatmullRomCurve3([V(-58, 0, 26), V(-44, 0, 34), V(-28, 0, 31), V(-14, 0, 22), V(0, 0, 20), V(12, 0, 19), V(18.6, 0, 12.5), V(18, 0, 5.5), V(14, 0, 1.2), V(9.6, 0, -.6)], false, 'centripetal');

const faiFurgone = env => {
  const g = new THREE.Group(), smalto = new THREE.MeshPhysicalMaterial({ color: '#1d4aa8', roughness: .38, metalness: .15, clearcoat: 1, clearcoatRoughness: .06, envMap: env, envMapIntensity: .5 }), vetri = tintaUnita('#0b111b', .08), nero = tintaUnita('#161616', .7);
  const cromo = new THREE.MeshStandardMaterial({ color: '#d9dde6', roughness: .16, metalness: 1, envMap: env, envMapIntensity: 1 });
  const p = new THREE.Shape(); p.moveTo(-2.55, .42); p.lineTo(-2.55, 2.3); p.quadraticCurveTo(-2.55, 2.55, -2.3, 2.55); p.lineTo(1.05, 2.55); p.quadraticCurveTo(1.35, 2.55, 1.5, 2.3); p.lineTo(2.02, 1.45); p.lineTo(2.55, 1.25); p.quadraticCurveTo(2.72, 1.18, 2.72, .95); p.lineTo(2.72, .42); p.closePath();
  const cassa = new THREE.Mesh(new THREE.ExtrudeGeometry(p, { depth: 1.72, bevelEnabled: true, bevelSize: .1, bevelThickness: .12, bevelSegments: 8, curveSegments: 24 }).translate(0, 0, -.86), smalto); cassa.castShadow = true; g.add(cassa);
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
  const ruote = []; const rg = new THREE.CylinderGeometry(.4, .4, .26, 48).rotateX(Math.PI / 2), cg = new THREE.CylinderGeometry(.1, .1, .29, 6).rotateX(Math.PI / 2);
  [[-1.55, .86], [1.75, .86], [-1.55, -.86], [1.75, -.86]].forEach(([x, z]) => { const r = new THREE.Group(); const a = new THREE.Mesh(rg, nero), ce = new THREE.Mesh(new THREE.CylinderGeometry(.27, .27, .27, 40).rotateX(Math.PI / 2), cromo); r.add(ce); for (let i = 0; i < 6; i++) { const f = new THREE.Mesh(new THREE.CylinderGeometry(.045, .045, .275, 16).rotateX(Math.PI / 2), nero); f.position.set(Math.cos(i * 1.0472) * .19, Math.sin(i * 1.0472) * .19, 0); r.add(f); } a.castShadow = true; r.add(a, new THREE.Mesh(cg, ottone)); r.position.set(x, .4, z); g.add(r); ruote.push(r); });
  // carrozzeria: paraurti, passaruota, fughe delle porte, specchietti, luci
  const plastica = tintaUnita('#14161c', .5), B = (w, h, d, x, y, z, m, r = .03) => { const b = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 3, Math.min(r, w / 2.1, h / 2.1, d / 2.1)), m); b.position.set(x, y, z); g.add(b); return b; };
  B(.26, .3, 2.06, 2.74, .56, 0, plastica, .08); B(.2, .26, 2.02, -2.66, .54, 0, plastica, .08); B(.05, .16, 1.0, 2.83, .98, 0, plastica, .02); B(.03, .025, 1.0, 2.865, .98, 0, cromo, .01); B(2.2, .14, 2.0, .1, .4, 0, plastica, .04);
  [-1, 1].forEach(l => { [-1.55, 1.75].forEach(x => { const a = new THREE.Mesh(new THREE.TorusGeometry(.5, .055, 12, 40, Math.PI), plastica); a.position.set(x, .4, l * .975); g.add(a); const buco = new THREE.Mesh(new THREE.CircleGeometry(.5, 40, 0, Math.PI), new THREE.MeshBasicMaterial({ color: '#05070c', side: THREE.DoubleSide })); buco.position.set(x, .4, l * .984); g.add(buco); });
    [[.5, 1.5, 1.55], [1.78, 1.05, .75]].forEach(([x, y, h]) => B(.014, h, .012, x, y, l * .982, plastica, .004)); B(.2, .035, .03, .72, 1.34, l * .995, cromo, .012); B(1.5, .014, .012, -.9, 2.28, l * .982, plastica, .004); B(.1, .24, .14, 1.62, 1.62, l * 1.14, plastica, .04); B(.05, .05, .16, 1.62, 1.5, l * 1.05, plastica, .02);
    B(.04, .42, .16, -2.67, 1.2, l * .84, new THREE.MeshStandardMaterial({ color: '#8e1410', roughness: .2, emissive: '#ff2a1a', emissiveIntensity: .9 }), .015); });
  B(.012, 1.7, .012, -2.672, 1.5, 0, plastica, .004); B(.03, .13, .5, -2.68, .82, 0, tintaUnita('#e9edf2', .5), .01); B(.03, .11, .46, 2.875, .62, 0, tintaUnita('#e9edf2', .5), .01);
  const fari = new THREE.MeshBasicMaterial({ color: '#ffe9bf', toneMapped: false });
  [-.68, .68].forEach(z => { const f = new THREE.Mesh(new RoundedBoxGeometry(.06, .2, .34, 2, .025), fari); f.position.set(2.82, .98, z); g.add(f); });
  // luce dei fari sull'asfalto
  const alone = dipinta(256, 128, (x, w, h) => { const l = x.createRadialGradient(40, h / 2, 4, 90, h / 2, 150); l.addColorStop(0, 'rgba(255,214,140,.95)'); l.addColorStop(.35, 'rgba(255,205,130,.4)'); l.addColorStop(1, 'rgba(255,200,120,0)'); x.fillStyle = l; x.beginPath(); x.moveTo(0, h * .3); x.lineTo(w, 0); x.lineTo(w, h); x.lineTo(0, h * .7); x.filter = 'blur(8px)'; x.fill(); });
  const fascio = new THREE.Mesh(new THREE.PlaneGeometry(8, 4.2).rotateX(-Math.PI / 2), new THREE.MeshBasicMaterial({ map: alone, transparent: true, opacity: .55, depthWrite: false, blending: THREE.AdditiveBlending })); fascio.position.set(6.6, .02, 0); g.add(fascio);
  return { g, ruote, fascio };
};

/* vista(T) → [bersaglio, telecamera]: niente case o alberi fra l'obiettivo e il furgone */
export const faiPaese = (vista, env) => {
  const linee = Array.from({ length: 26 }, (_, i) => vista(6.16 + i * .036)), libera = (x, z, raggio, alto) => linee.every(([a, b]) => { const dx = b.x - a.x, dz = b.z - a.z, k = clamp(((x - a.x) * dx + (z - a.z) * dz) / (dx * dx + dz * dz)), l = Math.hypot(a.x + dx * k - x, a.z + dz * k - z); return l > raggio || a.y + (b.y - a.y) * k > alto; });
  const g = new THREE.Group();
  const terra = new THREE.Mesh(new THREE.CircleGeometry(190, 64), tintaUnita('#8089ab', .97)); { const u = terra.geometry.attributes.uv; for (let i = 0; i < u.count; i++) u.setXY(i, u.getX(i) * 42, u.getY(i) * 42); terra.material.map = pietra('cemento'); dettaglia(terra.material, PIAZZA); terra.material.roughness = .7; } terra.rotation.x = -Math.PI / 2; terra.position.y = -.06; terra.receiveShadow = true; g.add(terra);
  // colline
  const coll = tintaUnita('#2c3856', 1);
  for (let i = 0; i < 16; i++) { const a = i / 16 * 6.283 + caso(i) * .3, r = 120 + caso(i, 1) * 40, m = new THREE.Mesh(new THREE.SphereGeometry(1, 28, 14), coll); m.scale.set(34 + caso(i, 2) * 24, 9 + caso(i, 3) * 13, 34 + caso(i, 4) * 20); m.position.set(Math.cos(a) * r, -3, Math.sin(a) * r); g.add(m); }
  // strada
  const nastro = (curva, largo, y, mat, n = 160) => { const P = curva.getSpacedPoints(n), pos = [], idx = []; P.forEach((p, i) => { const t = curva.getTangentAt(i / n), nx = -t.z, nz = t.x, l = Math.hypot(nx, nz); pos.push(p.x + nx / l * largo, y, p.z + nz / l * largo, p.x - nx / l * largo, y, p.z - nz / l * largo); if (i < n) idx.push(i * 2, i * 2 + 1, i * 2 + 2, i * 2 + 1, i * 2 + 3, i * 2 + 2); }); const b = new THREE.BufferGeometry(); b.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3)); b.setIndex(idx); b.computeVertexNormals(); const m = new THREE.Mesh(b, mat); m.material.side = THREE.DoubleSide; m.receiveShadow = true; g.add(m); };
  nastro(strada, 2.35, -.02, tintaUnita('#8b8069', .9)); nastro(strada, 1.95, -.005, dettaglia(tintaUnita('#3a3c46', .8), SUOLO), 260);
  { const n = 46, d = new THREE.InstancedMesh(new THREE.PlaneGeometry(1.1, .1).rotateX(-Math.PI / 2), tintaUnita('#d9d3c2', .8), n); for (let i = 0; i < n; i++) { const u = (i + .5) / n, p = strada.getPointAt(u), a = strada.getTangentAt(u); d.setMatrixAt(i, _m.compose(V(p.x, .004, p.z), _q.setFromAxisAngle(Y, Math.atan2(-a.z, a.x)), _s.set(1, 1, 1))); } d.receiveShadow = true; d.frustumCulled = false; g.add(d); }
  const via2 = new THREE.CatmullRomCurve3([V(-34, 0, 70), V(-30, 0, 31), V(-27, 0, 4), V(-22, 0, -30), V(-20, 0, -80)]); nastro(via2, 1.7, -.022, tintaUnita('#3d3b35', .85), 90);

  // case: tre tipi, ripetuti
  const intonaci = ['#efe4cf', '#ead4b2', '#e6c9a8', '#f0e9da', '#dcc4a4', '#e9d9bd'], tipi = [
    [scatola(5, 4.2, 6, 0, 2.1, 0, '#ffffff'), falda(5, 6, 1.35, 4.2, '#c0714a'), scatola(.6, 1, .6, 1.3, 5.2, 1.4, '#e6dcc9')],
    [scatola(5.4, 6.4, 5.4, 0, 3.2, 0, '#ffffff'), scatola(5.7, .22, 5.7, 0, 6.5, 0, '#e4d8c2'), scatola(2.2, 1.7, 2.4, -1, 7.4, -1, '#f4ecdc'), scatola(2.5, .16, 2.7, -1, 8.3, -1, '#c0714a')],
    [scatola(7, 3.3, 5, 0, 1.65, 0, '#ffffff'), scatola(3.6, 2.9, 5, -1.7, 4.7, 0, '#ffffff'), falda(3.6, 5, 1.05, 6.15, '#b8683f').translate(-1.7, 0, 0), scatola(3.6, .5, .12, 1.8, 3.55, 2.44, '#e4d8c2')],
  ].map(p => mergeGeometries(p.map(x => { x.deleteAttribute('normal'); x.computeVertexNormals(); return x; })));
  const fin = (l) => mergeGeometries(l.map(([x, y, z, ry]) => new THREE.BoxGeometry(.72, 1.05, .08).rotateY(ry).translate(x, y, z)));
  const q = Math.PI / 2, aperture = [], segna = l => { aperture.push(l); return fin(l); }, finestre = [
    segna([[-1.2, 1.6, 3.01, 0], [1.2, 1.6, 3.01, 0], [-1.2, 3.2, 3.01, 0], [1.2, 3.2, 3.01, 0], [2.51, 3.1, -1.5, q], [2.51, 3.1, 1.5, q], [2.51, 1.5, 0, q], [-2.51, 3.1, -1.5, q], [-2.51, 3.1, 1.5, q], [-1.2, 3.1, -3.01, 0], [1.2, 3.1, -3.01, 0]]),
    segna([[-1.5, 1.6, 2.71, 0], [1.5, 1.6, 2.71, 0], [-1.5, 3.5, 2.71, 0], [0, 3.5, 2.71, 0], [1.5, 3.5, 2.71, 0], [-1.5, 5.3, 2.71, 0], [1.5, 5.3, 2.71, 0], [2.71, 5.2, -1.4, q], [2.71, 5.2, 1.4, q], [2.71, 3.4, 0, q], [2.71, 1.6, 1.4, q], [-2.71, 5.2, -1.4, q], [-2.71, 3.4, 1.4, q], [0, 5.2, -2.71, 0], [1.5, 3.4, -2.71, 0]]),
    segna([[-2.2, 1.5, 2.51, 0], [.6, 1.5, 2.51, 0], [2.4, 1.5, 2.51, 0], [-2.6, 4.7, 2.51, 0], [-.9, 4.7, 2.51, 0], [3.51, 1.7, 0, q], [.11, 4.8, 0, q], [-3.51, 4.7, 1, q], [-3.51, 1.7, -1, q], [-1.7, 4.7, -2.51, 0]]),
  ];
  // infissi, davanzali, persiane, portoni e balconi: un secondo strato, con le stesse case
  // solo le facce che si vedono: mai quella contro il muro, e il solo fronte per le stecche sottili
  const listello = (w, h, d) => { const b = new THREE.BoxGeometry(w, h, d), i = b.index.array, f = Math.min(w, h) < .036 && Math.max(w, h) < .8 ? [4] : w < .036 ? [0, 1, 4] : [0, 1, 2, 3, 4]; b.setIndex(f.flatMap(k => [...i.slice(k * 6, k * 6 + 6)])); b.clearGroups(); return b; };
  const posa = (w, h, d, dx, dy, dz, [x, y, z, r], hex) => colora(listello(w, h, d).translate(dx, dy, dz).rotateY(z < 0 && !r ? Math.PI : x < 0 && r ? -q : r).translate(x, y, z), hex);
  const balconi = [[[1.2, 3.2, 3.01, 0]], [[-1.5, 3.5, 2.71, 0], [1.5, 5.3, 2.71, 0]], [[-.9, 4.7, 2.51, 0]]], portoni = [[0, .98, 3.01, 0], [0, .98, 2.71, 0], [-.8, .98, 2.51, 0]];
  const strati = aperture.map((l, i) => mergeGeometries([
    ...l.flatMap(f => [posa(1, .1, .1, 0, .6, .02, f, '#efe4cf'), posa(1, .09, .22, 0, -.57, .06, f, '#e6d9c0'), posa(.11, 1.16, .1, -.42, 0, .02, f, '#efe4cf'), posa(.11, 1.16, .1, .42, 0, .02, f, '#efe4cf'), posa(.035, 1.05, .03, 0, 0, .05, f, '#5a4632'), posa(.72, .035, .03, 0, .14, .05, f, '#5a4632'),
      ...[-1, 1].flatMap(k => [posa(.4, 1.14, .05, k * .69, 0, .05, f, '#3f63a8'), ...[-3, -2, -1, 0, 1, 2, 3].map(j => posa(.32, .035, .03, k * .69, j * .15, .085, f, '#2c4a86'))])]),
    ...balconi[i].flatMap(f => [posa(2.3, .12, .85, 0, -.66, .42, f, '#e6d9c0'), posa(2.3, .05, .05, 0, .22, .82, f, '#23262f'), ...Array.from({ length: 13 }, (_, j) => posa(.028, .84, .028, -1.12 + j * .187, -.19, .82, f, '#23262f')), ...[-1, 1].flatMap(k => [posa(.05, .05, .8, k * 1.13, .22, .42, f, '#23262f'), posa(.028, .84, .028, k * 1.13, -.19, .4, f, '#23262f')])]),
    posa(1.3, 2.1, .1, 0, .06, 0, portoni[i], '#e6d9c0'), posa(1.02, 1.9, .12, 0, 0, .03, portoni[i], '#5b3a22'), posa(.03, 1.9, .14, 0, 0, .04, portoni[i], '#2e1c10'), ...[-1, 1].flatMap(k => [.45, -.4].map(y => posa(.36, .66, .04, k * .26, y, .1, portoni[i], '#6d482c')))]));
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
    const via = l.map(a => Math.min(...pista.map(p => Math.hypot(p.x - a[0], p.z - a[1])))); l.splice(0, l.length, ...l.map((a, j) => [via[j], a]).sort((a, b) => a[0] - b[0]).map(a => a[1])); const c = new THREE.InstancedMesh(tipi[i], dettaglia(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .92 }), MURI), l.length), f = new THREE.InstancedMesh(finestre[i], luciCase, l.length); c.castShadow = c.receiveShadow = true; const st = new THREE.InstancedMesh(strati[i], new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .75 }), l.length); st.receiveShadow = true; st.frustumCulled = false; st.count = via.filter(d => d < 34).length; g.add(st);
    l.forEach(([x, z, r, s, n], k) => { _m.compose(V(x, 0, z), _q.setFromAxisAngle(Y, r), _s.set(s, s, s)); c.setMatrixAt(k, _m); f.setMatrixAt(k, _m); st.setMatrixAt(k, _m); c.setColorAt(k, new THREE.Color(intonaci[Math.floor(caso(n, 7) * intonaci.length)])); f.setColorAt(k, new THREE.Color().setScalar(caso(n, 8) > .3 ? 1 : .35)); });
    c.frustumCulled = f.frustumCulled = false; g.add(c, f);
  });
  // chiesa madre con cupola
  const ch = mergeGeometries([scatola(9, 9, 15, 0, 4.5, 0, '#efe2c8'), falda(9, 15, 2, 9, '#c0714a'), scatola(10, 11.4, 1.2, 0, 5.7, 7.6, '#f4ead6'), scatola(4, 1.6, 1.1, 0, 12.1, 7.6, '#f4ead6'), scatola(3, 17, 3, 5.6, 8.5, 6.4, '#ecdfc6'), scatola(3.4, .4, 3.4, 5.6, 13, 6.4, '#d9c7a4'), scatola(3.4, .4, 3.4, 5.6, 17, 6.4, '#d9c7a4'),
    colora(new THREE.CylinderGeometry(3.2, 3.2, 3, 24).translate(0, 11.4, -3), '#efe2c8'), colora(new THREE.SphereGeometry(3.3, 28, 14, 0, 6.2832, 0, 1.5708).translate(0, 12.9, -3), '#3d6bb5'), colora(new THREE.CylinderGeometry(.5, .5, 1.2, 12).translate(0, 16.6, -3), '#efe2c8'), colora(new THREE.ConeGeometry(2, 2.6, 4).rotateY(q / 2).translate(5.6, 18.5, 6.4), '#3d6bb5')].map(x => { x.deleteAttribute('normal'); x.computeVertexNormals(); return x; }));
  const cm = new THREE.Mesh(ch, dettaglia(new THREE.MeshStandardMaterial({ vertexColors: true, roughness: .9 }), MURI)); cm.position.copy(chiesa); cm.rotation.y = .75; cm.castShadow = cm.receiveShadow = true; g.add(cm);
  // alberi
  const alb = (geo, col, n, k, alto) => { const m = new THREE.InstancedMesh(geo, tintaUnita(col, .95, { vertexColors: !!geo.attributes.color }), n); let c = 0; for (let i = 0; c < n && i < n * 12; i++) { const a = caso(i, k) * 6.283, r = 9 + caso(i, k + 1) ** .7 * 92, x = Math.cos(a) * r, z = Math.sin(a) * r, d = Math.atan2(x, z) * 180 / Math.PI; if ((alto && d > 2 && d < 88 && r < 50) || pista.some(p => Math.hypot(p.x - x, p.z - z) < 3.8) || !libera(x, z, 3.4, 7) || posti.flat().some(p => Math.hypot(p[0] - x, p[1] - z) < 4.6) || chiesa.distanceTo(V(x, 0, z)) < 10) continue; const s = .7 + caso(i, k + 2) * .7; _m.compose(V(x, 0, z), _q.setFromAxisAngle(Y, a), _s.set(s, s * (.9 + caso(i, k + 3) * .3), s)); m.setMatrixAt(c++, _m); } m.count = c; m.castShadow = true; m.frustumCulled = false; g.add(m); };
  const chioma = (r, x, y, z, k) => { const f = new THREE.IcosahedronGeometry(r, 3), p = f.attributes.position, n = f.attributes.normal, col = new Float32Array(p.count * 3); f.deleteAttribute('uv');
    for (let i = 0; i < p.count; i++) { const X = p.getX(i) / r, Yv = p.getY(i) / r, Zv = p.getZ(i) / r, o = 1 + .15 * Math.sin(X * 11 + k) * Math.sin(Yv * 13 + k * 2) * Math.sin(Zv * 12) + .1 * (caso(Math.round((X + 2) * 97) + Math.round((Yv + 2) * 57) * 3 + Math.round((Zv + 2) * 31) * 7) - .5), chi = Math.round((X + 2) * 211) + Math.round((Yv + 2) * 137) * 3 + Math.round((Zv + 2) * 89) * 7, t = caso(chi, k), l = (.42 + .5 * (Yv * .5 + .5)) * (.72 + t * .62);
      p.setXYZ(i, X * r * o + x, Yv * r * o * .86 + y, Zv * r * o + z); n.setXYZ(i, X + (t - .5) * 1.1, Yv + .15 + (caso(chi, k + 4) - .5) * .6, Zv + (caso(chi, k + 9) - .5) * 1.1); col.set([l * .95, l, l * .86], i * 3); } f.setAttribute('color', new THREE.BufferAttribute(col, 3)); return f; };
  const tronco = colora(new THREE.CylinderGeometry(.09, .2, 1.8, 9).translate(0, .8, 0), '#6b5a48');
  alb(mergeGeometries([chioma(.86, 0, 2.35, 0, 1), chioma(.6, .62, 2.05, .2, 2), chioma(.56, -.55, 2.0, .32, 3), chioma(.52, .1, 1.95, -.62, 4), tronco]), '#8f9a86', 70, 11, false);
  alb(new THREE.LatheGeometry(new THREE.SplineCurve([[0, 0], [.42, .2], [.7, 1.2], [.74, 2.2], [.6, 3.9], [.34, 5.5], [0, 6.9]].map(p => new THREE.Vector2(...p))).getPoints(16), 16), '#1d2b45', 64, 31, true);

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

  const furgone = faiFurgone(env); g.add(furgone.g); const p1 = V(0, 0, 0), t1 = V(0, 0, 0), lung = strada.getLength();
  return {
    g, luciCase, furgone,
    muovi(u, t) {
      const k = clamp(u, 0, .9999); strada.getPointAt(k, p1); strada.getTangentAt(k, t1);
      furgone.g.position.set(p1.x, Math.sin(t * 5) * .006, p1.z); furgone.g.rotation.y = Math.atan2(-t1.z, t1.x); furgone.ruote.forEach(r => { r.rotation.z = -k * lung / .4; });
    },
  };
};
