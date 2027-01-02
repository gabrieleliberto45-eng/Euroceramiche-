# LD Ceramiche · Dall'idea alla posa (sito 3D)

`site/` è il sito pronto da pubblicare (statico, nessuna compilazione).

- `index.html` testi e struttura · `a/stile.css` grafica
- `a/percorso.js` percorso della camera, tappe, dettagli toccabili, cambio pavimento, visita guidata
- `a/l/*.webp` dodici superfici esposte nello showroom (`-m` = versione per telefono). Sono riproduzioni illustrative dei prodotti del negozio, disegnate da `sorgenti/superfici.py` e montate da `sorgenti/lastre.py`: vanno sostituite con le scansioni dei fornitori. Rovere e cemento partono da scansioni libere (CC0) di Poly Haven.
- `a/materie.js` materiali: piastrelle con fuga, riflessi, corte, mare, cielo, lastre in piedi
- `a/prodotti.js` **listino del negozio**: nomi, prezzi, confezioni, foto. I prezzi sono di esempio: quando metti quelli veri, imposta `PREZZI_DI_ESEMPIO=false`
- `a/negozio.js` + `a/negozio.css` negozio online: categorie, ricerca, calcolo m², carrello, ordine via email · `a/n/` foto dei prodotti
- `a/villa.json` + `a/casa.json` villa 3D · `a/lm_*.webp` luci calcolate in Blender
- `a/cielo.webp` cielo fotografico usato per sfondo e riflessi
- `a/foto-*.jpg` immagini della versione senza 3D (si attiva da sola se il dispositivo non ha WebGL)

`sorgenti/` contiene gli script con cui sono state create la villa e le luci (Blender / Python) e le prove automatiche.
Gli script usano percorsi della macchina di lavoro: vanno adattati prima di rilanciarli.

Crediti: three.js (MIT, `a/three-LICENZA.txt`), piante, vasi e cielo ("Autumn Field (Pure Sky)") Poly Haven (CC0).

## Le due ambientazioni
- `site/index.html` **versione scelta**: tutto al chiuso (`data-luogo="chiuso"` su `<html>`), senza terrazza. Lastre, posa e contatti stanno in uno showroom coperto; la porta che dava sulla terrazza è una parete di lastre.
- `site/aperto.html`: la versione all'aperto, con cortile sul mare e terrazza, tenuta da parte.

Usano gli stessi file di `site/a/`. `sala.webp` è la luce dello showroom, calcolata con `sorgenti/bakesala.py` e composta con `sorgenti/atlante.py`. Prove: `node provatappe.js`, `node prova.js 390x844 tocchi`; con `PAG=aperto.html` davanti si prova l'altra versione.

## Risoluzione
A schermo fermo si disegna sempre a piena risoluzione (tutti i punti del display, fino a 3840×2160; sui monitor a densità 1 al doppio). Solo se il dispositivo scende sotto i 25 fotogrammi al secondo si alleggerisce durante il movimento, e da fermi torna piena. Vedi `piena()` e `regola()` in `a/percorso.js`; prova: `node provaqualita.js telefono`.

## Il giro dello showroom (versione al chiuso)
La camera segue una strada ad anello: andata, curva, ritorno e volo sopra l'isola centrale verso la casa. Le esposizioni stanno sempre a destra e lo sguardo resta fermo rispetto al passo. Le misure sono in `sorgenti/giro.py` e in `GIRO`/`strada()`/`passeggiata()` di `percorso.js`: vanno cambiate insieme. `node verifica_giro.js` controlla velocità, rotazione e distanze.

Parete di fondo: sei lastre a tutta altezza, una diversa dall'altra (`FONDO` in `percorso.js`), con tre vasche freestanding davanti (`nera`, `tonda`, `retta` in `giro.py`/`arredi.py`). La vasca centrale sparisce durante la dissolvenza a p=2 e lascia il posto alla posa. Nota: ogni campo misura circa 4,3 × 6,6 m, più di una lastra vera.

Sei coppie di lastre si alternano a sei ambienti arredati (vasca, mobile cannettato, doccia, mobile in noce, lavabi a colonna, rubinetteria), modellati sulle foto del negozio: sono rappresentazioni, non scansioni dei prodotti. Ordine dei comandi: `giro.py` → `arredi.py` → `bakesala.py F C N S E W` e `bakesala.py vasca cannettato doccia noce lavabi rubinetti` → `atlante.py` (crea `sala.webp`) → `esporta_arredi.py` (crea `arredi.json` e `arredi.webp`).
