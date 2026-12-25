/* Lo sguardo della cinepresa: bagliore dell'oro, raggi di luce, nitidezza. Lo sfocato c'è solo intorno alla goccia d'acqua.
   La scena si disegna su una tela nascosta; il bagliore si calcola su copie piccole e di misura fissa, così costa uguale su ogni schermo. */
import { THREE } from './base.js';

const VERT = 'varying vec2 u; void main(){ u = uv; gl_Position = vec4(position.xy, 0., 1.); }';
const piatta = (w, h) => new THREE.WebGLRenderTarget(w, h, { depthBuffer: false, generateMipmaps: false });

export const faiSguardo = renderer => {
  // stessi colori della tela a schermo (tono e gamma già applicati), con bordi levigati
  const tela = new THREE.WebGLRenderTarget(4, 4, { samples: 4, generateMipmaps: false }); tela.texture.internalFormat = 'RGBA8'; tela.texture.colorSpace = THREE.SRGBColorSpace; tela.isXRRenderTarget = true;
  const a1 = piatta(4, 4), b1 = piatta(4, 4), a2 = piatta(4, 4), b2 = piatta(4, 4);
  const cam = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1), quadro = new THREE.Mesh(new THREE.PlaneGeometry(2, 2)), s = new THREE.Scene(); quadro.frustumCulled = false; s.add(quadro);
  const mat = (fragmentShader, uniforms) => new THREE.ShaderMaterial({ vertexShader: VERT, fragmentShader, uniforms, depthTest: false, depthWrite: false, toneMapped: false });
  // rimpicciolisce; in alfa va quanto quel punto è luce: l'oro e le lampade molto, il marmo bianco poco
  const riduci = mat(`uniform sampler2D m; uniform vec2 px; uniform float primo; varying vec2 u;
    vec4 l(vec2 p){ vec4 c = texture2D(m, p); if (primo < .5) return c; float a = max(c.r, max(c.g, c.b)), b = min(c.r, min(c.g, c.b)), s = (a - b) / max(a, .01); return vec4(c.rgb, smoothstep(.62, 1., a) * mix(.1, 1., smoothstep(.22, .55, s) * step(c.b, c.r))); }
    void main(){ vec4 c = vec4(0.); for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) c += l(u + (vec2(float(i), float(j)) - 1.5) * px); gl_FragColor = c / 16.; }`, { m: { value: null }, px: { value: new THREE.Vector2() }, primo: { value: 1 } });
  const sfuma = mat(`uniform sampler2D m; uniform vec2 d; varying vec2 u;
    void main(){ gl_FragColor = texture2D(m, u) * .1964 + (texture2D(m, u + d * 1.411) + texture2D(m, u - d * 1.411)) * .2969 + (texture2D(m, u + d * 3.294) + texture2D(m, u - d * 3.294)) * .0945 + (texture2D(m, u + d * 5.176) + texture2D(m, u - d * 5.176)) * .0104; }`, { m: { value: null }, d: { value: new THREE.Vector2() } });
  const U = { m: { value: tela.texture }, v1: { value: a1.texture }, v2: { value: a2.texture }, asp: { value: 1 }, centro: { value: new THREE.Vector2(.5, .5) }, sfoca: { value: 0 }, px: { value: new THREE.Vector2(.001, .001) }, nitido: { value: .15 }, bagliore: { value: 1 }, luce: { value: new THREE.Vector2(.5, .5) }, raggi: { value: 0 }, lampo: { value: 0 } };
  const fine = mat(`uniform sampler2D m, v1, v2; uniform float asp, sfoca, nitido, bagliore, raggi, lampo; uniform vec2 centro, luce, px; varying vec2 u;
    float h(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
    void main(){ vec2 d = u - centro, q = vec2(d.x * min(asp, 1.25), d.y); float r = length(q);
      // nitidezza adattiva: esalta i dettagli dove c'è margine, senza aloni sui bordi già netti
      vec3 c = texture2D(m, u).rgb, n = texture2D(m, u + vec2(0., px.y)).rgb, e1 = texture2D(m, u + vec2(px.x, 0.)).rgb, s1 = texture2D(m, u - vec2(0., px.y)).rgb, o = texture2D(m, u - vec2(px.x, 0.)).rgb;
      vec3 mn = min(c, min(min(n, s1), min(e1, o))), mx = max(c, max(max(n, s1), max(e1, o))), w1 = -sqrt(clamp(min(mn, 1. - mx) / max(mx, .001), 0., 1.)) * nitido; c = clamp((c + (n + s1 + e1 + o) * w1) / (1. + 4. * w1), 0., 1.);
      vec4 a = texture2D(v1, u), b = texture2D(v2, u); float f = smoothstep(.34, .95, r) * sfoca; c = mix(c, a.rgb, f);
      vec3 g = vec3(1., .76, .42) * (a.a * .5 + b.a * .85) * bagliore;
      if (raggi > .001) { vec2 p = u, e = (luce - u) / 20. * .92; float s = 0., w = 1.; p += e * h(gl_FragCoord.xy); for (int i = 0; i < 20; i++) { s += texture2D(v1, p).a * w; p += e; w *= .94; } g += vec3(1., .8, .48) * s / 11. * raggi; }
      if (lampo > .001) { vec2 l = (u - luce) * vec2(asp, 1.); g += vec3(1., .82, .52) * (exp(-dot(l, l) * 26.) * .8 + exp(-dot(l, l) * 5.) * .14) * lampo; }
      g = vec3(.94, .7, .34) * (1. - exp(-g * vec3(1.5, 1.35, 1.1))); c = 1. - (1. - c) * (1. - g); c *= 1. - smoothstep(.55, 1.25, length((u - .5) * vec2(1.15, 1.35))) * .34; c += (h(gl_FragCoord.xy) - .5) / 255.; gl_FragColor = vec4(c, 1.); }`, U);
  const passa = (m, dove) => { quadro.material = m; renderer.setRenderTarget(dove); renderer.render(s, cam); };
  const velo = (a, b, k) => { sfuma.uniforms.m.value = a.texture; sfuma.uniforms.d.value.set(k / a.width, 0); passa(sfuma, b); sfuma.uniforms.m.value = b.texture; sfuma.uniforms.d.value.set(0, k / a.height); passa(sfuma, a); };
  return {
    U, attivo: true,
    misura(w, h, asp) { tela.setSize(w, h); const h1 = Math.min(320, Math.round(h / 3)), w1 = Math.round(h1 * asp), h2 = Math.round(h1 / 3.2), w2 = Math.round(h2 * asp); [a1, b1].forEach(t => t.setSize(w1, h1)); [a2, b2].forEach(t => t.setSize(w2, h2)); U.asp.value = asp; U.px.value.set(1 / w, 1 / h); },
    disegna(scena, c) {
      if (!this.attivo) { renderer.setRenderTarget(null); renderer.render(scena, c); return; }
      renderer.setRenderTarget(tela); renderer.render(scena, c); this.peso = { chiamate: renderer.info.render.calls, triangoli: renderer.info.render.triangles }; const ombre = renderer.shadowMap.needsUpdate;
      riduci.uniforms.m.value = tela.texture; riduci.uniforms.primo.value = 1; riduci.uniforms.px.value.set(1 / a1.width / 4, 1 / a1.height / 4); passa(riduci, a1); velo(a1, b1, 1.15);
      riduci.uniforms.m.value = a1.texture; riduci.uniforms.primo.value = 0; riduci.uniforms.px.value.set(1 / a2.width / 4, 1 / a2.height / 4); passa(riduci, a2); velo(a2, b2, 1.5); velo(a2, b2, 2.4);
      passa(fine, null); renderer.shadowMap.needsUpdate = ombre;
    },
  };
};
