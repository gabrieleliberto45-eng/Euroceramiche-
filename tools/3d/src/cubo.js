/* Il cubo del marchio: 27 blocchi di pietra che si aprono e si ricompongono */
import { THREE, RoundedBoxGeometry, marmo, ottone, caso, mix, liscio, clamp } from './base.js';

export const faiCubo = () => {
  const g = new THREE.Group(), dentro = new THREE.Group(); g.add(dentro);
  dentro.quaternion.setFromEuler(new THREE.Euler(Math.atan(Math.SQRT1_2), 0, 0)).multiply(new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), -Math.PI / 4));
  const tipi = [marmo('verde-alpi'), marmo('calacatta'), marmo('marquinia'), marmo('travertino', { roughness: .32 }), ottone];
  const sceglie = [0, 1, 0, 3, 0, 2, 1, 0, 3, 0, 2, 0, 1, 4, 0, 0, 3, 1, 2, 0, 1, 0, 4, 0, 3, 0, 1];
  const geo = new RoundedBoxGeometry(.965, .965, .965, 3, .045), blocchi = [];
  for (let n = 0, x = -1; x < 2; x++) for (let y = -1; y < 2; y++) for (let z = -1; z < 2; z++, n++) {
    const m = new THREE.Mesh(geo, tipi[sceglie[n]]); m.castShadow = true;
    m.userData = { c: new THREE.Vector3(x, y, z), n, asse: new THREE.Vector3(caso(n) - .5, caso(n, 1) - .5, caso(n, 2) - .5).normalize() };
    dentro.add(m); blocchi.push(m);
  }
  const dir = new THREE.Vector3(), avanti = new THREE.Vector3(), lato = new THREE.Vector3(), w = new THREE.Vector3();
  return {
    g, dentro,
    /* e: quanto è aperto (0 = chiuso), t: tempo rallentato */
    muovi(e, t, cam) {
      if (cam) { g.updateMatrixWorld(); cam.getWorldDirection(avanti); }
      for (const b of blocchi) {
        const { c, n, asse } = b.userData, r = c.length(), rit = clamp(e * (1.25 - caso(n, 5) * .4), 0, 1.2);
        dir.copy(c).multiplyScalar(1 + .035 + .02 * Math.sin(t * .7 + n) + rit * (1.5 + caso(n, 3) * 1.6));
        if (r > 0) dir.addScaledVector(asse, rit * 1.1);
        b.position.copy(dir); b.position.y += Math.sin(t * .5 + n * 1.7) * .1 * rit;
        // chi si trova davanti all'obiettivo si scansa piano: la telecamera passa in mezzo, mai attraverso
        if (cam && e > .02) {
          w.copy(b.position).applyMatrix4(dentro.matrixWorld); const p = lato.subVectors(w, cam.position).dot(avanti), k = liscio(clamp((7 - p) / 5.2)) * liscio(clamp(e * 3));
          if (k > 0) { lato.addScaledVector(avanti, -p); const l = lato.length(), via = Math.max(0, 2.15 - l) * k; if (l < .05) lato.set(c.x >= 0 ? 1 : -1, .3, 0); w.addScaledVector(lato.normalize(), via); b.position.copy(dentro.worldToLocal(w)); }
        }
        b.quaternion.setFromAxisAngle(asse, rit * (1.1 + caso(n, 4) * 1.3) + rit * Math.sin(t * .22 + n) * .22);
      }
    },
  };
};
