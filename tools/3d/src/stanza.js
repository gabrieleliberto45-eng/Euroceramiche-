/* La stanza: piastrelle che volano al loro posto, arredo che si posa, acqua al rallentatore, abbinamenti che si girano */
import { THREE, V, RoundedBoxGeometry, pietra, marmo, ottone, ottoneSat, oro, tintaUnita, dipinta, contatto, LUCIDO, Tratti, caso, mix, liscio, liscio5, posato, clamp, seg } from './base.js';

export const L = 1.7, H = 3.4;
export const PALETTE = {
  calacatta: { sx: 'calacatta', dx: 'calacatta', pav: 'rovere', mobile: '#1d428a', metallo: '#d3a75c', telo: '#e8e2d6', sgabello: '#a9825a' },
  blu: { sx: 'intonaco', dx: 'marmo-blu', pav: 'travertino', mobile: '#8a5f3c', metallo: '#d3a75c', telo: '#1d428a', sgabello: '#a9825a' },
  marquinia: { sx: 'cemento', dx: 'marquinia', pav: 'rovere', mobile: '#2a2a2c', metallo: '#c98056', telo: '#c98056', sgabello: '#2a2a2c' },
  maiolica: { sx: 'intonaco', dx: 'maiolica', pav: 'cotto', mobile: '#eee9de', metallo: '#b98c3e', telo: '#2c4f8f', sgabello: '#a9825a' },
};
const RIP = { maiolica: [1.36, 0], rovere: [1.15, 1], travertino: [1.1, 1], calacatta: [.8, 1], 'marmo-blu': [.8, 1], marquinia: [.8, 1], intonaco: [1, 0], cemento: [1, 0], cotto: [.9, 1] };
const _m = new THREE.Matrix4(), _q = new THREE.Quaternion(), _q2 = new THREE.Quaternion(), _p = V(0, 0, 0), _s = V(1, 1, 1), _a = V(0, 0, 0);

class Posa {
  constructor({ nu, nv, w, h, base, u, v, n, parete, ombra, seme }) {
    this.dati = []; this.w = w; this.h = h;
    const geo = new RoundedBoxGeometry(w - .006, h - .006, .022, 2, .004), tot = nu * nv, off = new Float32Array(tot * 4), sw = this.sw = new THREE.InstancedBufferAttribute(new Float32Array(tot), 1), cal = this.cal = new THREE.InstancedBufferAttribute(new Float32Array(tot), 1);
    this.mat = new THREE.MeshStandardMaterial({ map: pietra(parete), roughness: LUCIDO[parete] });
    this.un = { mapB: { value: pietra(parete) }, repA: { value: new THREE.Vector2(...RIP[parete]) }, repB: { value: new THREE.Vector2(...RIP[parete]) }, dim: { value: new THREE.Vector2(w, h) }, rug: { value: new THREE.Vector2(LUCIDO[parete], LUCIDO[parete]) } };
    this.mat.onBeforeCompile = s => {
      Object.assign(s.uniforms, this.un);
      s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 aOff; attribute float aSw, aCal; varying vec4 vO; varying float vSw, vCal; varying vec2 vT;').replace('#include <uv_vertex>', '#include <uv_vertex>\nvO = aOff; vSw = aSw; vCal = aCal; vT = uv;');
      s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform sampler2D mapB; uniform vec2 repA, repB, dim, rug; varying vec4 vO; varying float vSw, vCal; varying vec2 vT;')
        .replace('#include <map_fragment>', 'vec2 loc = vT * dim; vec2 uA = (loc + vO.xy) * repA.x / 1.4 + vO.zw * repA.y, uB = (loc + vO.xy) * repB.x / 1.4 + vO.zw * repB.y; diffuseColor *= mix(texture2D(map, uA), texture2D(mapB, uB), vSw);')
        .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\nvec2 bo = min(vT, 1. - vT) * dim; totalEmissiveRadiance += vec3(1., .5, .12) * vCal * (.12 + 2.4 * (1. - smoothstep(.004, .02, min(bo.x, bo.y))));')
        .replace('float roughnessFactor = roughness;', 'float roughnessFactor = mix(rug.x, rug.y, vSw);');
    };
    this.mesh = new THREE.InstancedMesh(geo, this.mat, tot); this.mesh.castShadow = this.mesh.receiveShadow = true; this.mesh.frustumCulled = false;
    const qf = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(u, v, n));
    for (let j = 0, i = 0; j < nv; j++) for (let k = 0; k < nu; k++, i++) {
      const p = base.clone().addScaledVector(u, (k + .5) * w).addScaledVector(v, (j + .5) * h), r = q => caso(i + seme * 97, q);
      off.set([k * w, j * h, r(1), r(2)], i * 4);
      const da = p.clone().addScaledVector(n, 1.7 + r(3) * 2.4).add(V((r(4) - .5) * 3.2 + 1.1, r(5) * 2.4 + (n.y ? .4 : .2), (r(6) - .5) * 3.2 + 1.1));
      const asse = V(r(7) - .5, r(8) - .5, r(9) - .5).normalize();
      this.dati.push({ p, da, asse, giri: 1.6 + r(10) * 2.2, rit: r(11), ord: (n.y ? (k + j) / (nu + nv) : j / nv * .7 + k / nu * .3), n: i, d: 0 });
      this.mesh.setColorAt(i, new THREE.Color().setScalar(ombra(p) * (.94 + r(12) * .1)));
    }
    geo.setAttribute('aOff', new THREE.InstancedBufferAttribute(off, 4)); geo.setAttribute('aSw', sw); geo.setAttribute('aCal', cal);
    this.n = n; this.qf = qf; this.vAsse = v; this.ultimo = -1; this.cambio = null;
  }
  /* u: avanzamento della posa; t: tempo lento per il galleggiamento */
  muovi(u, t, dt) {
    let gira = false;
    if (this.cambio) { this.cambio.k += dt / 2.1; gira = true; }
    if (u === this.ultimo && !gira && (u >= 1 || u <= 0)) return; this.ultimo = u;
    for (const d of this.dati) {
      let giraCal = 0;
      const k0 = d.ord * .58 + d.rit * .12, e = posato(seg(u, k0, k0 + .3)), r = 1 - e, nasce = liscio(seg(u, k0 - .1, k0 + .05));
      _p.lerpVectors(d.da, d.p, e); _p.y += r * Math.sin(t * .6 + d.n) * .12; _p.x += r * Math.cos(t * .5 + d.n * 1.3) * .1;
      _q.copy(this.qf); if (r > 1e-4) _q.premultiply(_q2.setFromAxisAngle(d.asse, r * d.giri + r * Math.sin(t * .4 + d.n) * .2));
      if (gira) {
        const f = liscio5(seg(this.cambio.k, d.ord * .5 + d.rit * .08, d.ord * .5 + d.rit * .08 + .42));
        _p.addScaledVector(this.n, Math.sin(f * Math.PI) * .24); _q.premultiply(_q2.setFromAxisAngle(this.vAsse, f * Math.PI * 2)); this.sw.array[d.n] = f > .5 ? 1 : 0; giraCal = Math.sin(f * Math.PI) * .8;
      }
      _m.compose(_p, _q, _s.setScalar(Math.max(nasce, .0001))); this.mesh.setMatrixAt(d.n, _m); this.cal.array[d.n] = Math.max(giraCal, Math.min(1, r * 1.6) * .9);
    }
    _s.setScalar(1); this.mesh.instanceMatrix.needsUpdate = this.cal.needsUpdate = true;
    if (gira) { this.sw.needsUpdate = true; if (this.cambio.k >= 1.05) this.chiudi(); }
  }
  chiudi() { const { nome } = this.cambio; this.mat.map = pietra(nome); this.un.repA.value.set(...RIP[nome]); this.un.rug.value.x = LUCIDO[nome]; this.sw.array.fill(0); this.sw.needsUpdate = true; this.cambio = null; }
  cambia(nome) { if (this.cambio) this.chiudi(); this.un.mapB.value = pietra(nome); this.un.repB.value.set(...RIP[nome]); this.un.rug.value.y = LUCIDO[nome]; this.cambio = { nome, k: 0 }; }
}

/* acqua: rifrazione e riflessi calcolati su uno studio di luci immaginario. La forma è data da forma(uv), la normale ne segue */
const acqua = (testa, forma, uniformi = {}, { alfa = '1.', fondo = 0, lato = THREE.DoubleSide, istanze = false } = {}) => new THREE.ShaderMaterial({
  transparent: true, depthWrite: true, side: lato, uniforms: { uT: { value: 0 }, uA: { value: 1 }, ...uniformi },
  vertexShader: `uniform float uT; varying vec3 vN, vP; ${testa}
    ${forma ? `vec3 forma(vec2 q){ ${forma} }` : ''}
    void main(){ ${forma ? 'vec3 p = forma(uv), a = forma(uv + vec2(.004, 0.)) - p, b = forma(uv + vec2(0., .004)) - p, n = normalize(cross(a, b) + 1e-12);' : 'vec3 p = position, n = normal;'}
      mat4 M = modelMatrix${istanze ? ' * instanceMatrix' : ''}; vN = mat3(M) * n; vec4 w = M * vec4(p, 1.); vP = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
  fragmentShader: `uniform float uA; varying vec3 vN, vP;
    vec3 luci(vec3 d){ float su = smoothstep(.42, .72, d.y) * smoothstep(1.02, .8, d.y); float sx = smoothstep(.62, .78, -d.x) * smoothstep(.75, .35, abs(d.y - .1)); float de = smoothstep(.86, .93, d.x) * smoothstep(.8, .4, abs(d.y)); return vec3(1., .95, .86) * su * 1.5 + vec3(1., .82, .56) * sx * 1.7 + vec3(.86, .95, 1.) * de * 1.3; }
    vec3 intorno(vec3 d){ return mix(vec3(.006, .013, .032), mix(vec3(.015, .048, .14), vec3(.07, .13, .25), smoothstep(.2, .9, d.y)), smoothstep(-.35, .25, d.y)); }
    void main(){ vec3 V = normalize(cameraPosition - vP), N = normalize(vN); if (dot(N, V) < 0.) N = -N; float nv = clamp(dot(N, V), 0., 1.), f = .03 + .97 * pow(1. - nv, 5.);
      vec3 R = reflect(-V, N), Q = refract(-V, N, .75); vec3 c = ${fondo ? 'vec3(.003, .01, .028) + luci(R) * (.3 + f * .7) + intorno(R) * .42' : 'intorno(vec3(Q.x, -Q.y, Q.z)) * 1.5 + luci(vec3(Q.x * 1.5, -Q.y * 1.6, Q.z)) * .3 + luci(R) * (.42 + f * 1.4) + vec3(.5, .6, .76) * pow(1. - nv, 2.6) * .55'};
      float l = dot(c, vec3(.3, .55, .15)); gl_FragColor = vec4(c, clamp(${alfa}, 0., 1.) * uA);
      #include <tonemapping_fragment>
      #include <colorspace_fragment>
    }` });

export const RUB = V(.35, .985, -1.575);                               // base del rubinetto
const BOCCA = V(.35, 1.232, -1.392), PELO = 1.0, CENTRO = V(.35, 0, -1.4);

export const faiStanza = () => {
  const g = new THREE.Group(), buio = p => { const a = Math.min(p.x + L, 1), b = Math.min(p.z + L, 1), c = Math.min(p.y, .9) / .9; return p; };
  const ao = (...d) => d.reduce((s, x) => s * mix(.8, 1, liscio(clamp(x / 1.1))), 1);
  // guscio: muri grezzi visti anche da fuori
  const grezzo = new THREE.MeshStandardMaterial({ map: pietra('cemento'), color: '#b3b9cc', roughness: .95 }), fuori = tintaUnita('#efe4d0', .9), S = .2;
  const blocco = (w, h, d, x, y, z, m) => { const b = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), m); b.position.set(x, y, z); b.castShadow = b.receiveShadow = true; g.add(b); return b; };
  blocco(2 * L + S, H, S, -S / 2, H / 2, -L - S / 2 - .014, [fuori, fuori, fuori, fuori, grezzo, fuori]); blocco(S, H, 2 * L, -L - S / 2 - .014, H / 2, 0, [grezzo, fuori, fuori, fuori, fuori, fuori]); blocco(2 * L + S, .24, 2 * L + S, -S / 2, -.134, -S / 2, [fuori, fuori, grezzo, fuori, fuori, fuori]);
  const X = V(1, 0, 0), Yy = V(0, 1, 0), Z = V(0, 0, 1), t = .425;
  const pav = new Posa({ nu: 8, nv: 8, w: t, h: t, base: V(-L, 0, L), u: X, v: V(0, 0, -1), n: Yy, parete: PALETTE.blu.pav, ombra: p => ao(p.x + L, p.z + L), seme: 1 });
  const dx = new Posa({ nu: 4, nv: 8, w: t * 2, h: t, base: V(-L, 0, -L), u: X, v: Yy, n: Z, parete: PALETTE.blu.dx, ombra: p => ao(p.x + L, p.y + .1), seme: 2 });
  const sx = new Posa({ nu: 4, nv: 8, w: t * 2, h: t, base: V(-L, 0, L), u: V(0, 0, -1), v: Yy, n: X, parete: PALETTE.blu.sx, ombra: p => ao(p.z + L, p.y + .1), seme: 3 });
  const pose = [pav, dx, sx]; pose.forEach(p => g.add(p.mesh));

  /* ---- arredo ---- */
  const mobileM = tintaUnita(PALETTE.blu.mobile, .45), teloM = tintaUnita(PALETTE.blu.telo, .95), sgabM = tintaUnita(PALETTE.blu.sgabello, .6), bianco = new THREE.MeshStandardMaterial({ color: '#f4f1ea', roughness: .16 }), metallo = ottone.clone(), top = marmo('calacatta', { roughness: .22 });
  const pezzi = [], pezzo = (o, da, a, dove) => { o.traverse(m => { if (m.isMesh && m.castShadow !== null && !m.userData.noOmbra) { m.castShadow = true; m.receiveShadow = true; } }); g.add(o); pezzi.push({ o, da, a, p: o.position.clone(), dove }); return o; };
  const M = (geo, mat, x = 0, y = 0, z = 0) => { const m = new THREE.Mesh(geo, mat); m.position.set(x, y, z); return m; };
  const ombraA = (w, d, x, z, da, a) => { const c = contatto(w, d, 0); c.position.set(x, .013, z); g.add(c); ombre.push({ c, da, a }); }; const ombre = [];
  // vasca
  const vasca = new THREE.Group(), prof = [[0, .02], [.3, .02], [.335, .05], [.39, .4], [.425, .585], [.42, .6], [.4, .6], [.392, .575], [.355, .38], [.29, .17], [.2, .125], [0, .12]].map(p => new THREE.Vector2(...p));
  const vg = new THREE.LatheGeometry(prof, 72); vg.scale(1, 1, 2.02); vg.computeVertexNormals(); vasca.add(M(vg, bianco)); vasca.position.set(-1.12, .011, .42);
  const pelo = M(new THREE.CircleGeometry(.365, 56).rotateX(-Math.PI / 2).scale(1, 1, 2), new THREE.MeshStandardMaterial({ color: '#8f9cb3', roughness: .03, transparent: true, opacity: .62, envMapIntensity: 1.6 }), 0, .43, 0); pelo.userData.noOmbra = true; vasca.add(pelo); pezzo(vasca, 0, .34, V(0, 2.6, 1.2)); ombraA(1.35, 2.3, -1.12, .42, .2, .36);
  // colonna vasca
  const curva = p => new THREE.CatmullRomCurve3(p.map(q => V(...q)), false, 'catmullrom', .35), tubo = (p, r, n = 48) => new THREE.TubeGeometry(curva(p), n, r, 14);
  const col = new THREE.Group(); col.add(M(tubo([[0, 0, 0], [0, .5, 0], [0, .9, 0], [0, 1.0, .03], [0, 1.02, .12], [0, .98, .2], [0, .9, .215]], .017), metallo), M(new THREE.CylinderGeometry(.07, .07, .015, 32), metallo, 0, .008, 0), M(new THREE.CylinderGeometry(.012, .012, .12, 12).rotateZ(Math.PI / 2), metallo, .05, .82, 0)); col.position.set(-1.12, .011, -.62); pezzo(col, .3, .52, V(0, 1.6, .4));
  // mobile lavabo
  const mob = new THREE.Group(); mob.add(M(new RoundedBoxGeometry(1.5, .42, .5, 3, .012), mobileM, 0, 0, 0), M(new RoundedBoxGeometry(1.54, .045, .53, 3, .008), top, 0, .234, .005));
  for (let i = 1; i < 24; i++) if (i !== 12) mob.add(M(new THREE.CylinderGeometry(.018, .018, .38, 8, 1, false, -Math.PI / 2, Math.PI), mobileM, -.75 + i * .0625, 0, .245));
  mob.add(M(new THREE.BoxGeometry(.006, .4, .02), tintaUnita('#1a130c'), 0, 0, .25)); mob.position.set(.35, .62, -1.43); pezzo(mob, .12, .44, V(.6, .6, 2.6)); 
  // lavabo
  const lp = [[0, .012], [.13, .012], [.17, .03], [.205, .1], [.214, .142], [.209, .15], [.2, .147], [.19, .1], [.155, .046], [.1, .03], [.022, .026], [0, .026]].map(p => new THREE.Vector2(...p));
  const lav = new THREE.Group(); lav.add(M(new THREE.LatheGeometry(lp, 96), new THREE.MeshStandardMaterial({ color: '#1c2432', roughness: .2, envMapIntensity: .8 })), M(new THREE.CylinderGeometry(.021, .021, .006, 32), metallo, 0, .03, 0)); lav.position.set(CENTRO.x, .876, CENTRO.z); pezzo(lav, .36, .58, V(0, 1.3, .5));
  // rubinetto del lavabo
  const rub = new THREE.Group(); const y0 = .876; rub.position.set(RUB.x, y0, RUB.z - .055);
  const by = BOCCA.y - y0, bz = BOCCA.z - rub.position.z;
  rub.add(M(new THREE.CylinderGeometry(.026, .028, .012, 40), metallo, 0, .006, 0), M(tubo([[0, 0, 0], [0, .16, 0], [0, .33, 0], [0, .392, .02], [0, .415, .075], [0, .41, .14], [0, .385, bz - .012], [0, by + .012, bz]], .0125, 90), metallo), M(new THREE.CylinderGeometry(.0145, .0145, .02, 32), metallo, 0, by + .01, bz), M(new THREE.CylinderGeometry(.017, .017, .03, 32), metallo, .085, .015, 0), M(new RoundedBoxGeometry(.012, .012, .075, 2, .005), metallo, .085, .036, .022)); pezzo(rub, .46, .66, V(0, .9, .3));
  // specchio
  const sp = new THREE.Group(), riflesso = dipinta(512, 512, (x, w, h) => { let l = x.createLinearGradient(0, 0, w, h); l.addColorStop(0, '#b9b49f'); l.addColorStop(.45, '#5f656f'); l.addColorStop(1, '#222833'); x.fillStyle = l; x.fillRect(0, 0, w, h); x.filter = 'blur(26px)'; x.fillStyle = 'rgba(255,226,170,.85)'; x.beginPath(); x.arc(120, 150, 44, 0, 7); x.fill(); x.filter = 'blur(12px)'; x.fillStyle = 'rgba(255,255,255,.17)'; x.beginPath(); x.moveTo(300, 0); x.lineTo(410, 0); x.lineTo(150, h); x.lineTo(40, h); x.fill(); x.beginPath(); x.moveTo(450, 0); x.lineTo(485, 0); x.lineTo(225, h); x.lineTo(190, h); x.fill(); }),
    vetro = new THREE.MeshStandardMaterial({ color: '#ffffff', map: riflesso, roughness: .12, metalness: .55 }); sp.add(M(new THREE.CircleGeometry(.47, 72), vetro, 0, 0, .012), M(new THREE.TorusGeometry(.475, .013, 14, 90), metallo, 0, 0, .012), M(new THREE.CylinderGeometry(.47, .47, .02, 60).rotateX(Math.PI / 2), tintaUnita('#6b5836'), 0, 0, 0)); sp.position.set(.35, 1.93, -L + .025); pezzo(sp, .5, .76, V(0, .5, 2.2));
  // lampada
  const lam = new THREE.Group(), bulbo = new THREE.MeshStandardMaterial({ color: '#fff3dc', emissive: '#ffd08a', emissiveIntensity: 0, roughness: .35 }); lam.add(M(new THREE.SphereGeometry(.13, 40, 28), bulbo), M(new THREE.CylinderGeometry(.03, .045, .05, 28), metallo, 0, .14, 0), M(new THREE.CylinderGeometry(.004, .004, 1.3, 6), metallo, 0, .8, 0)); lam.children[0].userData.noOmbra = true; lam.position.set(-1.02, 2.0, -1.05); pezzo(lam, .56, .82, V(0, 1.6, 0));
  // sgabello, teli, vaso con ramo d'ulivo
  const sg = new THREE.Group(); sg.add(M(new THREE.CylinderGeometry(.19, .17, .42, 40), sgabM, 0, .21, 0), M(new RoundedBoxGeometry(.27, .055, .2, 3, .024), teloM, 0, .452, 0), M(new RoundedBoxGeometry(.26, .055, .19, 3, .024), tintaUnita('#f1ece2', .95), .005, .508, .003)); sg.rotation.y = .5; sg.position.set(-.28, .011, .78); pezzo(sg, .62, .86, V(1.2, 1.4, 1.2)); ombraA(.7, .7, -.28, .78, .76, .88);
  const vs = new THREE.Group(), fogliaG = new THREE.SphereGeometry(1, 8, 6).scale(.012, .036, .004), foglie = new THREE.InstancedMesh(fogliaG, tintaUnita('#8d9285', .7), 70); vs.add(M(new THREE.LatheGeometry([[0, 0], [.045, 0], [.062, .05], [.056, .12], [.024, .16], [.026, .185]].map(p => new THREE.Vector2(...p)), 36), tintaUnita('#c9a183', .8)));
  [0, 1, 2, 3, 4].forEach(r => { const a = r * 1.35, c = curva([[0, .15, 0], [Math.cos(a) * .035, .28, Math.sin(a) * .03], [Math.cos(a) * .11, .4, Math.sin(a) * .07]]); vs.add(M(new THREE.TubeGeometry(c, 12, .0022, 5), tintaUnita('#5b5138'))); for (let i = 0; i < 14; i++) { const p = c.getPointAt(.2 + i / 14 * .8); _q.setFromEuler(new THREE.Euler(caso(i, r) * 1.6 - .8, a + (i % 2 ? 1.2 : -1.2), (i % 2 ? .9 : -.9))); _m.compose(p.add(V((i % 2 ? .02 : -.02), .012, 0)), _q, _s.setScalar(1)); foglie.setMatrixAt(r * 14 + i, _m); } });
  foglie.frustumCulled = false; vs.add(foglie); vs.position.set(.93, .876, -1.47); pezzo(vs, .68, .9, V(.3, 1, .8));

  const luce = new THREE.PointLight('#ffc680', 0, 7, 1.7); luce.position.set(-1.02, 1.98, -1.0); g.add(luce);

  /* ---- acqua ---- */
  const A = new THREE.Group(); g.add(A); const h = BOCCA.y - PELO, u4 = (...v) => ({ value: new THREE.Vector4(...v) }), foglio = (a, b) => new THREE.PlaneGeometry(1, 1, a, b), metti = (geo, mat, p) => { const m = new THREE.Mesh(geo, mat); m.position.copy(p); m.frustumCulled = false; A.add(m); return m; }, velata = '.16 + pow(1. - nv, 1.8) * .55 + l * .8';
  const filoM = acqua('uniform vec4 uR;', `float an = q.x * 6.28318, y = clamp(1. - q.y, 0., 1.), stro = uR.y * (.5 + .5 * sin(y * 26. - uT * 7.));
    float r = uR.x * (1. - .3 * sqrt(y)) * (1. + .09 * sin(y * 30. - uT * 9. + an * 2.) + .05 * sin(y * 71. - uT * 15. - an)) * (1. - stro * .82); r *= smoothstep(uR.w - .02, uR.w + .03, y) * (1. - smoothstep(uR.z - .02, uR.z, y)); return vec3(sin(an) * r, -y * ${h.toFixed(4)}, cos(an) * r);`, { uR: u4(.0085, 0, 1, 0) }, { alfa: velata });
  const filo = metti(foglio(28, 90), filoM, BOCCA);
  // superficie nel lavabo: onde circolari calcolate, non disegnate
  const supM = acqua(`uniform vec4 uO; float onda(float r){ float a = uO.x * .0012 * sin(r * 210. - uT * 16.) * exp(-r * 12.); float e = (r - uO.z * .3) * 32.; float b = uO.y * .0085 * cos(e * 1.9) * exp(-e * e * .16) * exp(-uO.z * 1.4); float d = uO.w * .02 * exp(-r * r * 4200.); return a + b + d; }`,
    'float an = q.x * 6.28318, r = pow(max(q.y, 0.), 1.5) * .196; return vec3(sin(an) * r, onda(r), cos(an) * r);', { uO: u4(0, 0, 0, 0) }, { fondo: 1, alfa: '.94' });
  metti(foglio(80, 130), supM, V(BOCCA.x, PELO, CENTRO.z));
  // la goccia, la corona e gli schizzi
  const goccia = metti(foglio(48, 40), acqua('uniform vec4 uG;', 'float an = q.x * 6.28318, th = (1. - q.y) * 3.14159, s = sin(th), k = cos(th); float r = s * (1. - uG.x * .42 * smoothstep(-.2, 1., k)); return vec3(sin(an) * r, k * (1. + uG.x * .55 * smoothstep(0., 1., k)), cos(an) * r);', { uG: u4(0, 0, 0, 0) }, { alfa: '.8 + pow(1. - nv, 2.) * .2 + l' }), BOCCA);
  const schizzi = new THREE.InstancedMesh(new THREE.SphereGeometry(1, 18, 14), acqua('', '', {}, { istanze: true, alfa: '.8 + pow(1. - nv, 2.) * .2 + l' }), 46); schizzi.frustumCulled = false; A.add(schizzi);
  const corM = acqua('uniform vec4 uC;', 'float an = q.x * 6.28318, y = clamp(q.y, 0., 1.); float dito = .55 + .45 * pow(.5 + .5 * sin(an * 11. + sin(an * 3.) * .8), 1.5); float ra = uC.x * (1. + y * y * uC.z); return vec3(sin(an) * ra, y * uC.y * mix(1., dito, y), cos(an) * ra);', { uC: u4(.02, 0, 0, 0) }, { alfa: '.14 + pow(1. - nv, 1.7) * .6 + l * .75' });
  const corona = metti(foglio(132, 14), corM, V(BOCCA.x, PELO - .001, BOCCA.z)); corona.renderOrder = 2; schizzi.renderOrder = 3;
  const imp = V(BOCCA.x, PELO, BOCCA.z), getti = Array.from({ length: 46 }, (_, i) => { const a = i / 46 * 6.2832 * 2 + caso(i) * .4, v = .1 + caso(i, 1) * .16, su = .42 + caso(i, 2) * .5; return { vx: Math.cos(a) * v, vz: Math.sin(a) * v, vy: su, r: .0011 + caso(i, 3) ** 2 * .0036, da: caso(i, 4) * .012 }; });

  /* spigoli in oro: la stanza torna a essere il cubo del marchio */
  const o = L + .03, y1 = H + .02, sp2 = [[V(o, y1, o), V(-o - .2, y1, o)], [V(o, y1, o), V(o, y1, -o - .2)], [V(o, y1, o), V(o, -.25, o)], [V(-o - .2, y1, o), V(-o - .2, y1, -o - .2)], [V(o, y1, -o - .2), V(-o - .2, y1, -o - .2)], [V(-o - .2, y1, o), V(-o - .2, -.25, o)], [V(o, y1, -o - .2), V(o, -.25, -o - .2)], [V(o, -.25, o), V(-o - .2, -.25, o)], [V(o, -.25, o), V(o, -.25, -o - .2)]];
  const cornice = new Tratti(sp2.map(([a, b], i) => ({ a, b, da: i < 3 ? 0 : i < 5 ? .3 : .5, a1: i < 3 ? .5 : i < 5 ? .75 : 1 })), .022, oro); g.add(cornice.mesh);

  let mira = null; const colori = [[mobileM, 'mobile'], [teloM, 'telo'], [sgabM, 'sgabello'], [metallo, 'metallo']];
  return {
    g, luce, bulbo, A, pose, vetroSpecchio: vetro,
    cambia(nome) { const p = PALETTE[nome]; pav.cambia(p.pav); dx.cambia(p.dx); sx.cambia(p.sx); mira = colori.map(([m, k]) => [m, m.color.clone(), new THREE.Color(p[k]), 0]); },
    /* posa e arredo 0–1, w: capitolo dell'acqua 0–1, c: cornice */
    muovi({ posa, arredo, w, acceso, cornice: c }, t, dt) {
      pav.muovi(seg(posa, 0, .72), t, dt); dx.muovi(seg(posa, .16, .9), t, dt); sx.muovi(seg(posa, .28, 1), t, dt);
      for (const z of pezzi) { const k = seg(arredo, z.da, z.a), e = posato(k), r = 1 - e; z.o.visible = k > 0; z.o.position.copy(z.p).addScaledVector(z.dove, r); z.o.rotation.x = r * z.dove.z * .12; z.o.rotation.z = -r * z.dove.x * .14; z.o.scale.setScalar(mix(.82, 1, e)); }
      ombre.forEach(x => { x.c.material.opacity = .55 * liscio(seg(arredo, x.da, x.a)); });
      if (mira) { let vivo = false; mira.forEach(m => { m[3] = Math.min(1, m[3] + dt / 1.6); m[0].color.lerpColors(m[1], m[2], liscio(m[3])); if (m[3] < 1) vivo = true; }); if (!vivo) mira = null; }
      bulbo.emissiveIntensity = acceso * 2.4; luce.intensity = acceso * 5; cornice.disegna(c); cornice.mesh.visible = c > 0;
      /* acqua: lo scroll è il tempo */
      A.visible = arredo > .7 && w < 1; if (!A.visible) return;
      const pieno = liscio(seg(w, 0, .06)), stringe = liscio(seg(w, .3, .43)), stacca = seg(w, .42, .5), cade = seg(w, .47, .62), urto = seg(w, .62, .97);
      const tl = t * .5; filoM.uniforms.uT.value = supM.uniforms.uT.value = tl;
      filoM.uniforms.uR.value.set(mix(.0094, .0046, stringe), stringe, pieno * 1.03, stacca * 1.04); filo.visible = pieno > 0 && stacca < 1;
      const q = cade * cade, gy = mix(BOCCA.y - .012, PELO, q), osc = Math.sin(cade * 24) * .12 * (1 - cade), appesa = liscio(seg(w, .43, .49)), pera = 1 - liscio(seg(cade, 0, .3));
      goccia.visible = appesa > 0 && urto <= 0; const gr = .0118 * appesa; goccia.position.set(BOCCA.x, gy, BOCCA.z); goccia.scale.set(gr * (1 - osc * .5), gr * (1 + osc), gr * (1 - osc * .5)); goccia.material.uniforms.uG.value.x = pera;
      const T = urto * .24, cor = seg(urto, 0, .66); corona.visible = urto > 0 && cor < 1;
      corM.uniforms.uC.value.set(.012 + .058 * Math.sqrt(cor), .056 * Math.sin(Math.min(1, cor * 1.02) * Math.PI) ** .75, .5 + cor * .5, 0); corM.uniforms.uA.value = 1 - liscio(seg(cor, .8, 1));
      schizzi.visible = urto > 0; if (urto > 0) { getti.forEach((s, i) => { const u = Math.max(0, T - s.da), y = PELO + s.vy * u - 4.6 * u * u, v = s.vy - 9.2 * u, viva = u > 0 && y > PELO - .002 ? 1 : 0; _p.set(imp.x + s.vx * u, y, imp.z + s.vz * u); _a.set(s.vx, v, s.vz).normalize(); _q.setFromUnitVectors(Yy, _a); const st = 1 + Math.abs(v) * .5; _m.compose(_p, _q, _s.set(s.r / Math.sqrt(st) * viva, s.r * st * viva, s.r / Math.sqrt(st) * viva)); schizzi.setMatrixAt(i, _m); }); _s.setScalar(1); schizzi.instanceMatrix.needsUpdate = true; }
      supM.uniforms.uO.value.set(pieno * (1 - stacca), urto > 0 ? 1 : 0, urto, Math.sin(seg(urto, .4, .95) * Math.PI) * 1.7 - Math.sin(seg(urto, 0, .4) * Math.PI) * .9);
    },
  };
};
