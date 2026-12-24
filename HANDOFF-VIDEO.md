# HANDOFF – Reel/video Euroceramiche

Regole e procedura per produrre i video senza rileggere la chat.
Ultimo aggiornamento: 29/11/2026.

---

## 1. Regole di brand e contenuto (OBBLIGATORIE)

- **Marchio:** usa sempre **Euroceramiche**. Il logo ha il cubo, la scritta "EUROCERAMICHE", il motto "progettare insieme…" e 3 stelle oro.
  - Le stelle del logo vanno bene.
  - **Niente "stelline"**, cioè particelle o scintille decorative: richiesta esplicita del cliente.
- **Telefono:** NON mettere mai **391 911 3023**, è il numero di LD Ceramiche, un'altra azienda.
  - I contatti di Euroceramiche non li abbiamo ancora.
  - Nel finale scrivi solo: logo + nome prodotto + dati + **"Render 3D gratuito"** + **"Showroom · Niscemi"**.
- **Nessuna affermazione falsa:** niente recensioni, countdown, numeri, premi o dati inventati.
- **Dati tecnici veri dal catalogo:** gres porcellanato, **60×120 cm**, **10 mm**, **rettificato**.
  - Finitura **Lucido** per 34 prodotti.
  - Finitura **Opaco** per **V Beige** e **V Miele**, che sono effetto legno.
- **Frasi inventate:** slogan e taglines scritte da me vanno **sempre segnalate** al cliente da confermare.
  - "Posa a spina" per V Beige/V Miele è una deduzione dal disegno della piastrella: va segnalata.
- **"Tagina":** il cliente l'ha nominata, ma non compare nel catalogo. Non citarla finché non lo conferma.
- **Musica:** sempre **originale**, sintetizzata in Python, senza diritti. Mai brani esistenti.

## 2. Preferenze del cliente (feedback ricevuti)

- **IL PAVIMENTO DEVE ESSERE PROTAGONISTA.** Ultimo feedback: "si vede pochissimo il pavimento, scene ripetitive, semplificalo".
  - Inquadrature dall'alto o rasoterra in cui il pavimento riempie lo schermo.
  - Mobili solo di contorno.
  - Scene tutte diverse tra loro, durata **15 s**.
- **Stili apprezzati:**
  - "Bellissimo questo stile": il reel **Diamond Black** cinematografico (mobili reali + pavimento lucido + bande nere da cinema + grana + titoli Cormorant).
  - Il glow 3D di **Diamond Smeraldo** (ok).
- **Problemi segnalati, da non ripetere:**
  - Piastrella **sfocata**: mai ingrandire oltre circa 1× la risoluzione della foto.
  - Grafica "cartoon" e pavimento opaco quando il prodotto è lucido.
  - Scritte tipo "+ divano".
  - Stelline.
  - Cornice nera sfumata (ombra) attorno alle piastrelle nel catalogo.
- **Formato:** verticale **1080×1920**, 24 fps, 15–20 s, con musica.
  - Se il file supera circa 40 MB, fai anche una versione leggera (crf 23).
- **Ogni nuovo video:** cambia piastrella **e** stile rispetto ai precedenti (vedi §6).

## 3. Higgsfield (crediti del cliente)

- **Usalo SOLO per generare mobili/oggetti scontornati**, con il minimo dei crediti.
  - Impostazioni: `generate_image_batch`, modello `gpt_image_2_6`, `quality: high`, `resolution: 2k`, `background: transparent`, `output_format: png`, circa **2 crediti/immagine**.
  - Prompt tipo: "Product cutout photo of …, straight front view at eye level, entire object visible and centered, soft light, photorealistic, isolated on a fully transparent background, no floor, no shadow, no text".
- **Niente video Higgsfield** (circa 80 crediti per clip) senza chiedere.
- Crediti: al 01/12/2026 ne restano circa **53**. Un video AI costa 35 crediti a 720p (80 a 1080p), quindi ormai è fuori budget.
- **Rete:**
  - Download risultati consentito da `d8j0ntlcm91z4.cloudfront.net`: scarica con `curl` nell'ambiente "ld ceramiche".
  - Il **caricamento** su Higgsfield (`upload.higgsfield.ai`) è stato **negato** dal cliente: non caricare file.
- **Mobili già generati**, riutilizzabili gratis (in `scratchpad/cin2/`, `scratchpad/mgc/`, `scratchpad/cine/`):
  - divano bouclé avorio, poltrona pelle cognac, tavolino travertino, lampada ad arco ottone, ulivo;
  - tavolo pranzo rovere + 4 sedie, sospensione vetro ambrato, madia rovere scuro, quadro astratto (`art.jpg`), tenda lino;
  - letto bouclé, comodino noce con lampada, panca bouclé, sospensione rattan;
  - lampadario ad anello in ottone (`ring.png`), scultura bronzo su piedistallo (`sculpt.png`), coppia di poltrone in velluto smeraldo (`velvet.png`), vaso nero con pampas (`vase.png`), in `scratchpad/mgc/`.
  - File `.png` già ritagliati, max 1400 px. Gli originali sono in `scratchpad/hf_dl*`.

## 4. Catalogo e immagini

- **Fonti:**
  - Catalogo cliente: `scratchpad/cat/src.pdf`.
  - Prodotti: `scratchpad/cat/prods.json`, con 36 voci p01–p36 e i campi `name`, `finish`, `tile`, `tilesize`.
- **Usa SEMPRE `cat/<tile>`** (es. `cat/img/im-033-1150.jpg`).
  - **NON** `cat/assets/pNN_tile.jpg`: sono ridotte a 300×600 e quindi sfocate.
- Applica un leggero UnsharpMask (radius 1.2, percent 50).
- **Foto ad alta risoluzione** (≥ 800×1600), adatte a tutto schermo:
  - Extra White, Diamond Bright, Onice Cristallo, S1 Grey, Avion Onix, Onix Gold;
  - Diamond Champagne, Diamond Rosè, Onice Ambra, Zina Gold, Onice Opale;
  - Diamond Smeraldo, Aquamarina, Onix Green, Diamond Blue, Diamond Dark Blue, Diamond Grey;
  - Onix Grey, Dark Grey, Diamond Black, Black Gold, V Beige, V Miele.
- **Foto a BASSA risoluzione, evitare il tutto schermo:**
  - Onix Blue, Marble Beige, Alabastro, Statuario Gold, Carrara Gold (300×600);
  - Dune Beige, Dune Grey, Carrara Grey (~400×790);
  - Onix Rosa, Onix Smeraldo, Onix Black (≤ 500×1000).
- **Famiglie del catalogo:** Bianco, Oro, Champagne & Sabbia, Verde & Blu, Grigio & Nero, Legno. Il dettaglio è in `cat/build_catalog.py`, lista `FAM`.
- **Posa del pavimento:**
  - Marmi: alterna le lastre ruotate di **180°**. Mai specchiate, non è fisicamente possibile.
  - Effetto legno a spina (V Beige/V Miele): **non ruotare**, altrimenti il disegno si rompe.

## 5. Pipeline tecnica

- **Ambiente:** Chromium + Playwright preinstallati. `three@0.128.0` è in `scratchpad/apt/`: three.min.js, Reflector, EffectComposer, RenderPass, ShaderPass, UnrealBloomPass, BokehPass + shader.
- **Server locale:** serve la cartella scratchpad. Muore spesso: riavvialo prima di ogni render.
  ```
  cd scratchpad && (curl -s -o /dev/null http://127.0.0.1:8766/ || (setsid nohup python3 -m http.server 8766 --bind 127.0.0.1 >/dev/null 2>&1 &))
  ```
- **Pagina:** espone `window.frameAt(t)` (rendering deterministico al tempo t), `window.END` e `window.ready=1` (dopo il caricamento di immagini e **font**: usa `document.fonts.load` per ogni peso).
- **Runner:** `run.js` con le variabili `S` (cartella frame), `K/N` (worker paralleli), `TS` (fotogrammi di prova).
  - Per WebGL lancia Chromium con `--use-gl=swiftshader --enable-webgl --ignore-gpu-blocklist`.
  - Prova: `S=x TS=2,5,8 node run.js`, poi `python3 dia/sheet.py fr_x sheet.jpg` e guarda il provino.
  - Render completo: 4 worker `K=0..3 N=4` lanciati con `setsid nohup`, oppure con uno script `go.sh` + file `done.txt`.
  - Il runner **salta i frame già fatti**, quindi può ripartire dopo un'interruzione.
- **Montaggio:**
  ```
  ffmpeg -framerate 24 -i fr_X/f%04d.jpg -i music.wav -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out.mp4
  ```
- **Musica:** numpy → wav (vedi `mgc/music.py`, `cin2/music.py`, `glow/music.py`).
  - Strumenti: piano additivo, archi saw+lowpass, kick, fruscii, bassi profondi, riverbero FFT.
  - **Sincronizza** i colpi con i tempi delle scene.
- **Invio:** `SendUserFile` con percorso assoluto completo. Il messaggio al cliente va in **italiano**.

### Motori pronti (riusa, non riscrivere)

| Cartella | Cosa fa |
|---|---|
| `mgc/eng.js` + `eng.html?c=<config>` | **Motore principale cinematografico 3D** configurabile. Stanza con finestra, pavimento lucido (Reflector) o opaco, mobili come piani con ombre reali, luci per fase (giorno / tramonto / sera), sfocatura di campo, bloom, grana, bande nere. Grafiche in `MG` (titoli lettera per lettera, etichette agganciate al 3D, cornice, lampi) e in `mg2d.js` (intro con lastra 2D, scheda tecnica con lente). Esempi di config: `a2.js` (Diamond Dark Blue), `b2.js` (V Miele) = **formato "pavimento protagonista" 15 s, da usare come base**. `a.js`/`b.js` = versioni da 20 s (bocciate: troppo arredo). |
| `cin2/` | S1 Grey cinematografico mattina → tramonto → sera (base di `mgc`). |
| `cine/` | Diamond Black cinematografico 2.5D (canvas, pavimento in prospettiva + mobili). |
| `glow/` | 3D glow con forme che si trasformano (sfera → anello → lastra) + bloom. |
| `kn/` | Stile presentazione prodotto (linea 10 mm → lastra → posa → riflesso → render bianco). |
| `dia/` | Motion graphics 2D: `rose.js` rivista, `blue.js` tavola di posa (dritta / sfalsata 1/3 / spina di pesce), `black.js` composizione a riquadri, `arch.js` tavola architettonica in assonometria con luce solare; `base.js`/`page.html`/`run.js`/`sheet.py`. |
| `mg/` | 2D: `mg.html` collezione, `mgw.html` legno, `mg2.html` forme geometriche, `mg3.html` editoriale (Diamond Champagne), `mg4.html` tabellone a palette (Onix Gold). |
| `dark/`, `wood/`, `liv/` | Vecchi reel 3D (cubo-logo Black Gold, V Miele camera, marmo bianco). |

### Errori già incontrati

- Il server cade spesso: riavvialo prima di ogni render.
- `arc` con raggio negativo dovuto all'easing "back": proteggi con `if (r > 1)`.
- Font non caricati al primo frame: precaricali con `document.fonts.load`.
- **Reflector:** nascondi il pavimento (e i piani di ombra) durante il passaggio dello specchio, con l'override di `onBeforeRender` e la lista `hide`. Senza, non si vede nessun riflesso.
- **Esposizione:** la luce ambientale (environment map) schiarisce tutto. Regola `envMapIntensity` per ogni fase e tieni l'esposizione tra 0.65 e 0.95.
- Pavimento blu scuro: le ombre non si vedono, usa chiazze di luce.
- Piani dei mobili: la luce deve arrivare da davanti o di lato, mai di taglio, altrimenti l'ombra diventa una linea.
- Testo chiaro su scene chiare: aggiungi una sfumatura scura sotto il testo.
- Non usare un dominio senza autorizzazione: il proxy blocca. Per la rete usa `update_environment` dopo `get_environment`, e solo con il consenso del cliente.

## 6. Video già fatti (non ripetere combinazione piastrella + stile)

- Marmo bianco 4 facce (LD) · reel prima/dopo · film brand Euroceramiche (anche 4K)
- **V Miele:**
  - camera 3D;
  - cinematografico camera da letto;
  - pavimento protagonista.
- **Black Gold:** cubo-logo che si apre.
- Collezione motion graphic (34 superfici) e versione legno con **V Beige**.
- Onix Blue in forme geometriche: foto a bassa risoluzione, bocciato perché sfocato.
- **Diamond Champagne:** editoriale.
- **Onix Gold:** tabellone a palette + zoom nella O.
- **Dark Grey:** presentazione stile keynote.
- **Diamond Rosè:** rivista.
- **Diamond Blue:** tavola delle pose.
- **Diamond Black:**
  - composizione a riquadri;
  - **cinematografico, il preferito**.
- **Diamond Dark Blue:**
  - tavola architettonica;
  - cinematografico 20 s;
  - **pavimento protagonista 15 s**.
- **Diamond Smeraldo:** glow 3D.
- **S1 Grey:** cinematografico giornata.
- **Onix Gold:** "La luce dentro la pietra" (v2 con ingresso cinematografico: lampo da lente + lastra che ruota in 3D + raggi di luce, `dia/og2.js`).
- **Black Gold:** SPOT cinematografico 20 s (`mgc/spot.js` + `MG2.cine` in `mg2d.js`). È il formato di riferimento per gli spot.
- **Catalogo PDF:** `cat/Catalogo-Euroceramiche-2026.pdf` (52 pagine) e piano reel di 36 giorni in `cat/piano-reel-36-giorni.md`.

## 7. In attesa dal cliente

- Telefono, indirizzo e contatti Euroceramiche.
- Conferma delle frasi inventate e di "posa a spina".
- Conferma del nome "Tagina".
- Foto HD di Onix Blue e degli altri prodotti a bassa risoluzione.
- File originale del logo.

> ⚠️ La cartella scratchpad (`/tmp/claude-0/.../scratchpad`) è temporanea: se il container viene ricreato si perde. Per conservare motori e risorse bisogna copiarli nel repository o in un altro archivio.

## 8. Aggiornamento 22/12/2026 – NUOVO MOTORE BLENDER (da preferire)

- Il container è stato ricreato: **scratchpad, catalogo PDF, mobili ritagliati e vecchi motori sono persi**. I PNG Higgsfield si riscaricano dai link nella cronologia; il catalogo va richiesto al cliente.
- **Crediti Higgsfield: esauriti (0,15).**
- `pip install bpy` funziona (Blender 5.3, Python 3.13): render **Cycles** reale, luce e riflessi veri. Modelli, materiali e cieli gratis da Poly Haven (`api.polyhaven.com`, `dl.polyhaven.org`).
- Progetto completo in `video/villa-black-gold/`: `dl.py` (asset) → `build.py` (scena villa) → `render.py`/`loop.sh` (frame, riparte da solo) → `ov.js` (titoli) → `music.py` → `comp.py` (bloom, grana, titoli) → ffmpeg. I percorsi presuppongono `scratchpad/ph` e `scratchpad/villa`, con la lastra in `villa/tile.png`.
- Tempi: 720x1280 a 7 campioni + denoise = circa 20 s/frame su 4 core (circa 2 ore per 14 s). Prima fai sempre un'anteprima a W=180.
- Lastra Black Gold in `black-gold-tile.jpg`: **ricostruita** da un vecchio render (`rect.py`), da sostituire con la foto del catalogo quando torna disponibile.
- Il logo in `ov.html` è ridisegnato in vettoriale: serve il file originale.
- Per cambiare piastrella basta sostituire `tile.png` e rifare `build.py`.
- Video fatto: **villa di lusso, piano sequenza esterno → salone, Black Gold, 17,5 s**.

## 9. Aggiornamento 23/12/2026 – quattro ville (`video/ville-2/`)

- Un reel per villa: mare (Onix Gold), notte (Diamond Dark Blue), chalet (V Miele opaco), giardino (Diamond Smeraldo). **Non ripetere** queste combinazioni di piastrella, ambiente e carattere tipografico.
- `tutti.sh` fa rendering, titoli, musica e MP4 in catena e riprende da dove si era fermato.
- 864×1536 a 5 campioni, ingrandito a 1080×1920 in `comp.py`: circa 25 s a fotogramma con due processi da 2 thread. Non spegnere `use_light_tree`: di notte le luci sfarfallano.
- Il contenitore si spegne quando la sessione resta inattiva: tenere sempre un'attesa in background attiva durante il rendering, altrimenti si ferma (i fotogrammi già fatti restano).
- Sito nuovo nella radice del repository; i recapiti si completano nel blocco `NEGOZIO` in `js/site.js`.

### Stato reel in villa (23/12): tutti e quattro consegnati
- Mare = Onix Gold, notte = Diamond Dark Blue, chalet = V Miele, giardino = Diamond Smeraldo. Per i prossimi cambiare piastrella, architettura, stanza, carattere e musica.
- **Colore fedele**: prima di consegnare confrontare il pavimento del video con la foto della piastrella. Le luci calde lo fanno virare (Smeraldo diventava oliva): si corregge in `comp.py`, solo dagli interni in poi, senza rifare i fotogrammi.
- Se gli interni sono scuri, schiarire la sola luminosità in `comp.py`, così il legno resta caldo.
- `finish_noov.sh` rimonta senza rigenerare i titoli (prima cancellare i fotogrammi da rifare in `out_<scena>/`).
- Memoria: due processi di rendering occupano circa 13 GB su 16. Non lanciare il montaggio di un reel mentre se ne renderizza un altro.

## 10. Aggiornamento 23/12/2026 sera – tre reel in onice (`video/ville-2/`)

- `attico.py` = onice grigio (9 facce), attico notturno sulla città, cabina armadio; carattere Syncopate, musica jazz.
- `curva.py` = onice avorio (4 facce), villa bianca curva di giorno, scala elicoidale, piscina interna; carattere Italiana, pianoforte e arpa.
- `duo.py` = i due insieme, villa nel bosco: galleria con pavimento avorio e pareti grigie, poi bar con pavimento grigio e pareti avorio; Cormorant Garamond, violoncello.
- `lib2.py` contiene i pezzi nuovi: piastrelle a più facce senza due uguali vicine, solai curvi, scala, divani curvi, pianoforte, acqua di piscina, città.
- **Nomi confermati dal cliente: Onice Brown (il grigio/tortora) e Onice Beige (l'avorio).** Formato, spessore e finitura non ancora confermati: non scriverli. I testi si cambiano in `ov.html` senza rifare i fotogrammi.
- Memoria: `heavy.py <scena>` elenca gli oggetti più pesanti. Tenere ogni scena sotto circa 4 milioni di poligoni (con 10 milioni un processo è stato chiuso dal sistema).

**Onice Beige consegnato (23/12).** Pavimenti chiari: in `comp.py` usare `CL` (nitidezza venature) e `BT` (soglia bagliore) e confrontare sempre pavimento e foto (rapporto rosso/blu della piastrella ≈1,11). Attico: la torre in primo piano ha facciata vera (`tower`, `roommat`, `streetmat` in `lib2.py`), niente finestre piatte giganti.

**Onice Brown consegnato (24/12).** Pavimento corretto con `ONX` fino a rosso/blu ≈1,17 (piastrella 1,155): la luce calda di camino e tramonto lo rendeva rosato. Consegnato anche il mix Beige & Brown (`duo`): serie dei tre reel onice completa.

**Traiettoria camera:** la curva tra i punti chiave può uscire di lato e attraversare stipiti o muri (successo in `duo` tra 6,3 e 6,7 s: 8 fotogrammi neri). Prima del rendering stampare x/y della camera ogni 0,2 s vicino alle porte e fare fotogrammi di prova proprio nel passaggio; per ritoccare un solo tratto usare `fix(t,v)` nella scena. A montaggio finito cercare sempre i salti di luminosità tra fotogrammi. `W2` in `comp.py` = secondo bilanciamento quando cambia stanza.
