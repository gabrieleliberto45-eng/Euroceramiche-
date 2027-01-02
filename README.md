# Euroceramiche Niscemi — sito web

Nuova versione del sito **euroceramiche-niscemi.it**: stesse pagine, logo a cubo e
motto "progettare insieme", con una veste nuova costruita sul cubo del marchio (vedi `PRODUCT.md`). Testi riscritti da zero; dal vecchio
sito sono presi solo i dati (contatti, servizi, categorie, marchi).

## Struttura

```
index.html                    Home
chi-siamo.html                Chi siamo
arredo-bagno.html             Arredo bagno (+ accessori)
pavimenti-rivestimenti.html   Pavimenti e rivestimenti
sanitari-rubinetteria.html    Sanitari e rubinetteria
servizi.html                  Servizi, rendering 3D, FAQ
contatti.html                 Contatti, orari, indicazioni
privacy.html                  Informativa privacy (da far verificare)
assets/css/site.css           stile comune
assets/js/site.js             script comune + CONFIG (contatti, WhatsApp)
assets/js/viaggio.js          viaggio in 3D (file compilato: non modificarlo a mano)
assets/img, assets/fonts      foto (stock Pexels, provvisorie), materiali e caratteri self-hosted
tools/build.py                genera tutte le pagine (header, footer e modulo condivisi)
tools/3d/                     sorgenti del viaggio in 3D (three.js)
tools/materiali.py            genera i materiali disegnati e il disegno del bagno (numpy, scipy, Pillow)
tools/foto.py                 scarica le foto stock e le prepara: quadrate a 1600 px, copie leggere `-p`, bagno a 2560 px
design-system/euroceramiche/  sistema di design della skill + decisioni applicate
archivio/                     versioni precedenti (scura cinematografica, chiara)
```

## Modificare il sito

- Testi e pagine: modificare `tools/build.py`, poi `python3 tools/build.py`.
- Viaggio in 3D: sorgenti in `tools/3d/src` (`regia.js` = telecamera e luci di ogni capitolo,
  `stanza.js`, `paese.js`, `galleria.js`, `progetto.js`, `cubo.js` = i luoghi). Poi, in `tools/3d`:
  `npm install` la prima volta e `npm run build`.
- Contatti e numero WhatsApp: blocco `CONFIG` in `assets/js/site.js`.
- Orari: tabella in `contatti()` dentro `tools/build.py` (formato `HH:MM-HH:MM`).
- Foto: sostituire i file in `assets/img/` mantenendo gli stessi nomi.
  Se cambia `bagno.webp`, rilanciare `python3 tools/materiali.py` per rifare il disegno.
- Recensioni: il pulsante apre le stelle della scheda Google (`CONFIG.googleRecensioni` in `assets/js/site.js`), il modulo arriva via WhatsApp o email. Quelle da mostrare si aggiungono a `RECENSIONI` in `tools/build.py`:
  solo vere, tutte, non solo le migliori.
- Appuntamenti: giorni, ore, ferie e preavviso in `CONFIG.appuntamenti` di `assets/js/site.js`. Senza agenda il modulo manda una
  richiesta da confermare; con `agenda` (istruzioni in `tools/agenda-google.gs`) prenota in Google Calendar e nasconde le ore occupate.
- Cartellino con codice QR per lo showroom: `python3 tools/cartellino.py` (PDF A5 e PNG in `cartellino/`), da rifare quando si
  imposta `CONFIG.googleRecensioni`.
- Definizione: il viaggio parte con le superfici leggere e, a sipario alzato, le sostituisce con quelle piene
  (`assets/img/materiali/hd/` e le foto a 1600 px). La tela è alla risoluzione dello schermo, fino al 4K; la scena
  scende di definizione solo se serve davvero alla fluidità (`qualita` in `tools/3d/src/main.js`).

## Prima di pubblicare

- Foto reali dello showroom e dei lavori.
- Verificare orari, numero civico (23 o 27) e numero WhatsApp.
- Far verificare `privacy.html`.

Pubblicazione: qualsiasi hosting statico (GitHub Pages, Netlify, spazio web) — si carica la cartella così com'è.
