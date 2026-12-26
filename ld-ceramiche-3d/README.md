# LD Ceramiche · Dall'idea alla posa (sito 3D)

`site/` è il sito pronto da pubblicare (statico, nessuna compilazione).

- `index.html` testi e struttura · `a/stile.css` grafica
- `a/percorso.js` percorso della camera, tappe, dettagli toccabili, cambio pavimento, visita guidata
- `a/materie.js` materiali: piastrelle con fuga, riflessi, corte, mare, cielo, lastre in piedi
- `a/prodotti.js` **listino del negozio**: nomi, prezzi, confezioni, foto. I prezzi sono di esempio: quando metti quelli veri, imposta `PREZZI_DI_ESEMPIO=false`
- `a/negozio.js` + `a/negozio.css` negozio online: categorie, ricerca, calcolo m², carrello, ordine via email · `a/n/` foto dei prodotti
- `a/villa.json` + `a/casa.json` villa 3D · `a/lm_*.webp` luci calcolate in Blender
- `a/cielo.webp` cielo fotografico usato per sfondo e riflessi
- `a/foto-*.jpg` immagini della versione senza 3D (si attiva da sola se il dispositivo non ha WebGL)

`sorgenti/` contiene gli script con cui sono state create la villa e le luci (Blender / Python) e le prove automatiche.
Gli script usano percorsi della macchina di lavoro: vanno adattati prima di rilanciarli.

Crediti: three.js (MIT, `a/three-LICENZA.txt`), piante, vasi e cielo ("Autumn Field (Pure Sky)") Poly Haven (CC0).

## Versione al chiuso
`site/chiuso.html` è la stessa visita con lastre, posa e contatti dentro uno showroom coperto (`data-luogo="chiuso"` su `<html>`). Usa gli stessi file di `site/a/`, più `sala.webp` (luce di pavimento, soffitto e pareti, calcolata con `sorgenti/bakesala.py` e composta con `sorgenti/atlante.py`). `index.html` resta la versione all'aperto. Prove: `PAG=chiuso.html node prova.js 390x844 tocchi`.
