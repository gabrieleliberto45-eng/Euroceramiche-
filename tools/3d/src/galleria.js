/* Lo showroom: lastre sospese che si girano al passaggio e quattro foto come finestre */
import { THREE, V, RoundedBoxGeometry, marmo, ottone, oro, texture, caso, mix, liscio, clamp, seg } from './base.js';

export const PASSO = 13, INIZIO = -40, PIANO = -5;
const VOCI = [
  { foto: 'faccia-arredo', col: '#8b918e', lastre: ['calacatta', 'marmo-blu', 'rovere'] },
  { foto: 'faccia-rivestimenti', col: '#b8b0a6', lastre: ['marquinia', 'maiolica', 'calacatta'] },
  { foto: 'faccia-pavimenti', col: '#6d6a5c', lastre: ['rovere', 'cotto', 'travertino'] },
  { foto: 'faccia-sanitari', col: '#7c818a', lastre: ['cemento', 'marmo-blu', 'marquinia'] },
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
  // pavimento: ogni esagono sale dal buio, arriva rovente d'oro e si raffredda quando si posa
  const Rg = .55, La = Math.sqrt(3) * Rg, eg = new THREE.CylinderGeometry(Rg - .012, Rg - .012, .16, 6, 1).translate(0, -.08, 0), dati = [];
  for (let j = 0; j < 112; j++) for (let i = -13; i <= 13; i++) dati.push([(i + (j % 2) / 2) * La, -20.5 - j * 1.5 * Rg]);
  const uZ = { value: 0 }, uT = { value: 0 }, em = new THREE.MeshStandardMaterial({ roughness: .42, metalness: .05, envMapIntensity: .22 });
  em.onBeforeCompile = s => {
    Object.assign(s.uniforms, { uZ, uT });
    s.vertexShader = s.vertexShader.replace('#include <common>', `#include <common>
      uniform float uZ, uT; varying vec3 vL; varying float vCal, vCaso; float ca(vec2 p){ return fract(sin(dot(p, vec2(12.98, 78.23))) * 43758.5); }
      float arrivo, sorte; mat3 giro(float a, float b){ float c = cos(a), s = sin(a), d = cos(b), e = sin(b); return mat3(1., 0., 0., 0., c, s, 0., -s, c) * mat3(d, e, 0., -e, d, 0., 0., 0., 1.); }`)
      .replace('#include <beginnormal_vertex>', `#include <beginnormal_vertex>
      vec2 cen = instanceMatrix[3].xz; sorte = ca(cen); float lon = uZ - cen.y + abs(cen.x) * .55 + sorte * 5.; arrivo = 1. - smoothstep(9.5, 25., lon); arrivo = 1. - pow(1. - arrivo, 2.2); mat3 G = giro((1. - arrivo) * (1.5 + sorte * 2.5), (1. - arrivo) * (sorte - .5) * 4.); objectNormal = G * objectNormal;`)
      .replace('#include <begin_vertex>', `vec3 transformed = G * position; vL = position; vCaso = sorte; vCal = (1. - arrivo) + .5 * smoothstep(.9, .985, arrivo) * (1. - smoothstep(.985, 1., arrivo));
      transformed.y -= (1. - arrivo) * (4.5 + sorte * 5.); transformed.y += .035 * sin(uT * .8 + cen.y * .5 + cen.x * .7) * smoothstep(1.5, 5., abs(cen.x));`);
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vL; varying float vCal, vCaso;')
      .replace('#include <map_fragment>', `vec2 e = vL.xz / ${Rg.toFixed(3)}; float an = atan(e.x, -e.y) / 6.28318 + 1.; float sp = fract(an + 1. / 6.) * 3.; float fa = floor(sp);
        vec3 tono = fa < .5 ? vec3(.009, .036, .16) : fa < 1.5 ? vec3(.003, .011, .05) : vec3(.005, .02, .09); tono *= .82 + vCaso * .4;
        vec2 ae = abs(e); float bordo = max(ae.x * 1.1547, ae.y + ae.x * .57735); float rr = length(e), raggio = min(fract(sp), 1. - fract(sp)) * 2.0944 * rr; float larg = fwidth(bordo) * .8 + .008;
        float linea = max(smoothstep(.965 - larg, .975, bordo), 1. - smoothstep(.012, .012 + larg * 1.4, raggio)) * step(-.01, vL.y); diffuseColor.rgb = mix(tono, vec3(.5, .27, .06), linea * .7);`)
      .replace('#include <emissivemap_fragment>', '#include <emissivemap_fragment>\ntotalEmissiveRadiance += vec3(1., .5, .1) * (linea * (.05 + min(vCal * 1.6, 1.) * 3.6) + vCal * .16);');
  };
  const pav = new THREE.InstancedMesh(eg, em, dati.length), mm = new THREE.Matrix4(); dati.forEach(([x, z], i) => pav.setMatrixAt(i, mm.makeTranslation(x, PIANO, z))); pav.frustumCulled = false; pav.receiveShadow = true; g.add(pav);
  [-3.9, 3.9].forEach(x => { const f = new THREE.Mesh(new THREE.BoxGeometry(.035, .012, 92), oro); f.position.set(x, PIANO + .008, -66); g.add(f); });

  const gl = new RoundedBoxGeometry(1.5, 2.9, .05, 2, .012), uv = gl.attributes.uv;
  VOCI.forEach((v, i) => {
    const z = INIZIO - i * PASSO, lato = i % 2 ? -1 : 1;
    const q = new THREE.Group(), mat = finestra(); mat.uniforms.map.value = texture(`assets/img/${v.foto}-p.webp`, v.col, `assets/img/${v.foto}.webp`);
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
      uZ.value = zc; uT.value = t;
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
