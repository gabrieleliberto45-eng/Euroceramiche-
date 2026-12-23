/* Lo showroom: lastre sospese che si girano al passaggio e quattro foto come finestre */
import { THREE, V, RoundedBoxGeometry, marmo, ottone, oro, texture, dipinta, caso, mix, liscio, clamp, seg } from './base.js';

export const PASSO = 13, INIZIO = -40, PIANO = -5;
const VOCI = [
  { foto: 'faccia-arredo', col: '#8b918e', lastre: ['calacatta', 'verde-alpi', 'rovere'] },
  { foto: 'faccia-rivestimenti', col: '#b8b0a6', lastre: ['marquinia', 'maiolica', 'calacatta'] },
  { foto: 'faccia-pavimenti', col: '#6d6a5c', lastre: ['rovere', 'cotto', 'travertino'] },
  { foto: 'faccia-sanitari', col: '#7c8a86', lastre: ['cemento', 'verde-alpi', 'marquinia'] },
];
/* foto con profondità: lo sguardo si sposta e l'immagine scorre dietro alla cornice, come da una finestra */
const finestra = map => new THREE.ShaderMaterial({
  uniforms: THREE.UniformsUtils.merge([THREE.UniformsLib.fog, { map: { value: null }, luce: { value: 1 } }]), fog: true,
  vertexShader: `varying vec2 vU; varying vec3 vP, vC;
    #include <fog_pars_vertex>
    void main(){ vU = uv; vP = position; vC = (inverse(modelMatrix) * vec4(cameraPosition, 1.)).xyz; vec4 mvPosition = modelViewMatrix * vec4(position, 1.); gl_Position = projectionMatrix * mvPosition;
    #include <fog_vertex>
    }`,
  fragmentShader: `uniform sampler2D map; uniform float luce; varying vec2 vU; varying vec3 vP, vC;
    #include <fog_pars_fragment>
    void main(){ vec3 d = normalize(vP - vC); vec2 s = clamp(d.xy / max(.35, -d.z), -.7, .7) * .16; vec2 u = (vU - .5) * .8 + .5 + s * (1. - abs(vU - .5) * .4);
      vec3 c = texture2D(map, clamp(u, .002, .998)).rgb; float b = min(min(vU.x, 1. - vU.x), min(vU.y, 1. - vU.y)); c *= mix(.55, 1., smoothstep(0., .07, b)) * luce;
      gl_FragColor = vec4(c, 1.);
      #include <colorspace_fragment>
      #include <fog_fragment>
    }`,
});

export const faiGalleria = () => {
  const g = new THREE.Group(), lastre = [], quadri = [];
  // pavimento a cubi lucido
  const R = 64, W = Math.round(Math.sqrt(3) * R * 2), T = dipinta(W * 2, R * 6, (x, w, h) => {
    const a = Math.sqrt(3) / 2 * R * (w / (Math.sqrt(3) * R * 4)); const toni = ['#1d463c', '#143a31', '#0f2c25'];
    for (let r = -1; r < 6; r++) for (let c = -1; c < 6; c++) { const cx = c * a * 2 + (r % 2 ? a : 0), cy = r * 1.5 * R;
      [[[0, -R], [a, -R / 2], [0, 0], [-a, -R / 2]], [[-a, -R / 2], [0, 0], [0, R], [-a, R / 2]], [[a, -R / 2], [0, 0], [0, R], [a, R / 2]]].forEach((q, f) => { x.beginPath(); q.forEach(([X, Y], i) => x[i ? 'lineTo' : 'moveTo'](cx + X, cy + Y)); x.closePath(); x.fillStyle = toni[f]; x.fill(); x.strokeStyle = 'rgba(207,169,104,.4)'; x.lineWidth = 1.4; x.stroke(); }); }
  });
  T.wrapS = T.wrapT = THREE.RepeatWrapping; T.repeat.set(9, 34);
  const pav = new THREE.Mesh(new THREE.PlaneGeometry(26, 92), new THREE.MeshStandardMaterial({ map: T, roughness: .4, metalness: 0, envMapIntensity: .32 })); pav.rotation.x = -Math.PI / 2; pav.position.set(0, PIANO, -66); pav.receiveShadow = true; g.add(pav);
  [-3.9, 3.9].forEach(x => { const f = new THREE.Mesh(new THREE.BoxGeometry(.035, .012, 92), oro); f.position.set(x, PIANO + .008, -66); g.add(f); });

  const gl = new RoundedBoxGeometry(1.5, 2.9, .05, 2, .012), uv = gl.attributes.uv;
  VOCI.forEach((v, i) => {
    const z = INIZIO - i * PASSO, lato = i % 2 ? -1 : 1;
    const q = new THREE.Group(), mat = finestra(); mat.uniforms.map.value = texture(`assets/img/${v.foto}.webp`, v.col);
    const im = new THREE.Mesh(new THREE.PlaneGeometry(2.7, 2.7), mat), b = .06, s = 2.7 + b;
    [[s + b, b, 0, s / 2], [s + b, b, 0, -s / 2], [b, s, s / 2, 0], [b, s, -s / 2, 0]].forEach(([w, h, x, y]) => { const c = new THREE.Mesh(new THREE.BoxGeometry(w, h, .16), ottone); c.position.set(x, y, 0); q.add(c); });
    q.add(im); q.position.set(lato * 2, PIANO + 1.95, z); q.userData = { z, lato, i, mat }; g.add(q); quadri.push(q);
    v.lastre.forEach((nome, k) => {
      const m = new THREE.Mesh(gl, marmo(nome)); m.castShadow = true;
      const l2 = k === 0 ? -lato : k === 1 ? lato : -lato, zz = z + [1.6, -4.6, -6.6][k];
      m.position.set(l2 * (k === 0 ? 3.1 : 2.25), PIANO + 1.95, zz); m.userData = { z: zz, lato: l2, n: i * 3 + k, y: PIANO + 1.95 }; g.add(m); lastre.push(m);
    });
  });
  // portale di luce in fondo
  const alone = new THREE.Mesh(new THREE.PlaneGeometry(30, 16), new THREE.MeshBasicMaterial({ color: '#f3d9ab', toneMapped: false, fog: false, transparent: true, opacity: 0 })); alone.position.set(0, PIANO + 5, -111); g.add(alone);
  return {
    g, quadri,
    /* z della telecamera: le lastre si aprono quando ci si avvicina */
    muovi(zc, t, luce) {
      for (const m of lastre) {
        const d = zc - m.userData.z, k = liscio(seg(d, 15, 3.2)), { lato, n } = m.userData;
        m.rotation.y = -lato * mix(1.5 + caso(n) * .5, .5, k) + Math.sin(t * .3 + n) * .05; m.rotation.z = (1 - k) * (caso(n, 2) - .5) * .5; m.rotation.x = (1 - k) * (caso(n, 3) - .5) * .4;
        m.position.y = m.userData.y + (1 - k) * (.5 + caso(n, 1) * 1.1) + Math.sin(t * .45 + n * 2.1) * .045;
      }
      for (const q of quadri) { const d = zc - q.userData.z, k = liscio(seg(d, 17, 6)); const apre = liscio(seg(d, 4.7, 1.3)); q.rotation.y = -q.userData.lato * mix(mix(1.15, .2, k), 1.5, apre); q.position.x = q.userData.lato * (2 + apre * .75); q.position.y = PIANO + 1.95 + Math.sin(t * .4 + q.userData.i) * .03; q.userData.mat.uniforms.luce.value = mix(.25, 1.06, k); }
      alone.material.opacity = luce;
    },
  };
};
