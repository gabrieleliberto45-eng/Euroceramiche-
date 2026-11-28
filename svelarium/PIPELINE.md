# Svelarium: produzione giornaliera automatica

Canale: **Svelarium** ("ogni giorno un segreto svelato"). Lingua: italiano.
Ogni giorno: **3 Short** (uno di **storia**, uno di **misteri**, uno di **scienza**) per il **giorno dopo**,
consegnati all'utente come file + testi: li carica lui a mano su YouTube Shorts e TikTok (niente Metricool).

## Risorse fisse
- Metricool brand Svelarium (`blogId 8287937`) NON si usa più per pubblicare. MAI usare il brand `riskly63`.
- Higgsfield (piano PLUS): immagini `gpt_image_2_6`, `aspect_ratio 9:16`; voce `text2speech_v2`,
  `variant elevenlabs`, `voice_type preset`, `voice_id 95429266-c0ac-4137-a209-63b8812b0f23`, `use_unlim false`.
- Max 8 job immagini in parallelo: inviare in gruppi da 8.
- Budget: ~25 crediti/giorno. Se il saldo Higgsfield è < 30, NON produrre: fermarsi e segnalarlo.

## Calendario settimanale (giorno di PUBBLICAZIONE = giorno dopo l'esecuzione)
| Giorno | Slot 1 (12:00) | Slot 2 (19:00) | Slot 3 (21:30) |
|---|---|---|---|
| Lunedì, Giovedì | storia | scienza/spazio | **ENIGMA** |
| Mercoledì, Sabato | storia | **TOP 5** | misteri |
| Martedì, Venerdì, Domenica | storia | scienza/spazio | misteri |
Almeno 3 Short a settimana devono essere di **spazio/scienza con foto NASA reali**.
L'esecuzione della **domenica** prepara anche la **compilation settimanale** (vedi sotto).

## Titoli (formule che funzionano, ispirate ai canali di divulgazione italiani più grandi)
- "Gli scienziati hanno **appena** scoperto…" / "La NASA ha rilevato…" / "James Webb ha visto qualcosa di **impossibile**…"
- "**Dopo** 100 / 600 / 2.000 anni, … ha **finalmente** una spiegazione" (usare solo se è vero)
- "**Perché nessuno** riesce a…" / "Ecco perché…"
- "Il libro / tempio / cibo che **NESSUNO**…" + una parola emotiva (terrificante, inquietante, impossibile, incredibile)
- Una o due parole in MAIUSCOLO, massimo un'emoji, ≤ 70 caratteri. Niente promesse false: il titolo deve essere vero.
- Notizie recenti ("appena", "nuova scoperta"): **verificare con WebSearch** su fonti serie (NASA, ESA, Nature, università,
  ANSA/Le Scienze) e citare la fonte in descrizione. Se non si trova conferma, cambiare argomento.

## Formato ENIGMA (lunedì e giovedì, slot 21:30)
- 18-25 s. Apertura: "Solo una persona su dieci risolve questo enigma." → enigma in 2-3 frasi → "Hai tre secondi."
  → tre scene brevissime con "3", "2", "1" a tutto schermo → "Scrivi la risposta nei commenti." → "La risposta è..."
  e il video riparte dall'apertura (loop: **la risposta NON si dice mai** nel video).
- Prendere l'enigma da `topics.md` (sezione Enigmi), che contiene anche la risposta: scriverla in `testi.md` con
  il consiglio di **fissarla come commento il giorno dopo**.
- Immagini: illustrative (IA consentita se serve: in quel caso etichetta).

## Compilation settimanale (esecuzione della domenica)
- Prendere gli Short consegnati negli ultimi 7 giorni (cartelle `work/consegna/`) e unirli con
  `.venv/bin/python -I compile.py work/consegna/<data>/compilation.mp4 "<titolo 1>" file1.mp4 "<titolo 2>" file2.mp4 ...`
  (formato 16:9, cartello "#n + titolo" tra un video e l'altro). Ordine: i più forti per primi.
- Titolo: "N curiosità che non sapevi: storia, misteri e scienza (settimana del GG mese)" o simile; descrizione con
  l'elenco dei capitoli (timestamp 00:00 ...) e le fonti delle immagini. Consegnarla insieme ai 3 Short del lunedì.

## Formato Top 5 (due volte a settimana)
Quando il giorno di pubblicazione (il giorno DOPO l'esecuzione) è **mercoledì o sabato**, lo Short di scienza (o quello della categoria con meno argomenti)
è una **Top 5** presa dalla sezione "Top 5" di `topics.md` (al posto dell'argomento singolo di quella categoria).
- Struttura (30-40 s, stesse regole del formato corto, senza saluto finale): apertura ("Cinque ... che non conoscevi. Resta fino al numero uno."), poi dal **numero cinque
  al numero uno**, 1-2 frasi ciascuno, il più sorprendente per ultimo; chiusura Svelarium.
- Ogni elemento inizia con la parola del numero ("Numero cinque: ...", ..., "Numero uno: ...") così l'allineamento è facile.
- 7 scene: 1 = apertura, 2-6 = numeri 5..1, 7 = chiusura (riusa l'immagine dell'apertura). 6 immagini.
- `HEAD`: scena 1 il titolo della classifica ("TOP 5", "...") ; scene 2-6 il numero grande ("#5", colore g; "#1" colore r)
  e sotto il nome dell'elemento in 2-4 parole.
- Titolo YouTube/TikTok: "TOP 5 ... 🤯 #shorts". Stessi controlli di qualità e stesse regole sui fatti.

## Giorni già coperti (aggiornare a ogni consegna)
- 6 Short al giorno dal **29/11** (richiesta dell'utente). Stato:
  - **29/11 COMPLETO**: YouTube = 6 miei (09:00 fulmine, 10:30 otturazioni, 12:00 tramonto su Marte, 14:00 Earthrise, 16:00 Torre di Pisa, 18:00 Vichinghi; i 3 del pacchetto 29/11 l'utente li ha pubblicati il 28/11); TikTok = 7.
  - **30/11 e 1/12: MANCANO 3 Short ciascuno** (YouTube ha i 3 dell'utente, TikTok ne ha 4). La prossima esecuzione
    (29/11) produce 3 Short per il 30/11 e 3 per l'1/12, da pubblicare su YouTube E TikTok alle **09:00, 14:00, 18:00**
    (orari liberi: l'utente ha caricato i suoi su YouTube in altri orari). Il 30/11 è lunedì: uno dei 3 è l'ENIGMA? No: l'enigma
    del 30/11 c'è già (aereo); fare curiosità, storia/mistero e spazio NASA, senza ripetere argomenti della settimana.
  - Dal **2/12 (mercoledì)**: 6 Short completi al giorno secondo la tabella "6 SHORT AL GIORNO".
- La compilation settimanale si fa nell'esecuzione che avviene **di domenica** (calendario reale), con gli Short della settimana.
- La routine produce per il **primo giorno non ancora completo**, poi aggiorna questa sezione.

## STILE IMMAGINI (dal 27/11, decisione dell'utente: "tutti nello stile del primo Short del Colosseo")
Gli Short NON animati non usano più foto d'archivio/stampe (all'utente sembrano "noiosi, senza senso"): usano
**ricostruzioni cinematografiche IA** come il primo video del Colosseo (velarium): `gpt_image_2_6`, 9:16, 7-8 immagini,
"Photorealistic cinematic film still, <epoca, luogo>, <scena VIVA con persone che fanno qualcosa legato alla frase>,
dramatic golden light, epic historical movie look, vertical composition, no text". Ogni immagine illustra esattamente la
frase della sua scena (niente immagini generiche). Per lo spazio: ricostruzioni cinematografiche (astronauti, sonde,
pianeti visti da vicino), eventualmente 1-2 foto NASA vere se spettacolari. Etichetta "Contenuti alterati: Sì" su TUTTI.
Foto d'archivio solo OGNI TANTO (al massimo 1-2 Short a settimana, quando la foto vera è il punto forte, es. una foto
NASA spettacolare o una foto storica famosa): fanno meno visualizzazioni.
**Varietà degli argomenti:** mai due Short sullo stesso tema o sulla stessa epoca/luogo nella stessa settimana (es. non
Roma due volte); i temi del canale restano SEMPRE e SOLO tre: STORIA, MISTERO, SCIENZA (lo spazio fa parte di scienza).
La varietà è DENTRO questi tre: storia di epoche e continenti diversi (preistoria, Egitto, Grecia, Roma, Medioevo,
Rinascimento, '800, '900); misteri diversi (sparizioni, enigmi archeologici, leggende, miti da sfatare); scienza diversa
(spazio, corpo umano, natura, invenzioni e scoperte). Prima di scegliere, rileggere gli argomenti degli
ultimi 7 giorni in topics.md. Se una categoria si esaurisce, aggiungere argomenti nuovi e verificati.
Costo: ~6-8 crediti a Short normale. Lo Short animato del giorno usa **3** clip animate (non 4) per stare nel budget
(~22 crediti). Totale ~950 crediti/mese: se il saldo scende sotto 150 prima del rinnovo, fare animati solo lun-mer-ven.

## Priorità: YouTube Shorts (dal 28/11, decisione dell'utente: "mi interessano gli short")
Dati: su YouTube quasi tutti fanno 1.200-2.400 views (record: Colosseo col tetto 3.501, immagini IA FERME con zoom);
TikTok resta debole (70-250). L'animazione NON ha dimostrato di portare più views e costa ~3 volte tanto.
Quindi: ottimizzare tutto per YouTube Shorts: gancio nella prima frase e titolo grande nel primo fotogramma,
titoli YouTube con le formule che funzionano, argomenti forti (Roma/Colosseo, spazio, miti smentiti, misteri),
durata 30-40 s con loop. TikTok si continua a programmare, ma è secondario.
Dati YouTube del 28/11 (screenshot dell'utente): Olympus Mons "600 KM da Milano a Napoli" 4,3K (record), TOP 5 record
del Sistema Solare 2,9K, Yang Liwei 2,7K, enigma fiammifero 2,5K, Napoleone 2,3K, fuoco greco 2,2K.
Cosa funziona: un NUMERO enorme paragonato a qualcosa di familiare italiano (Milano-Napoli, l'Everest, lo stadio),
lo spazio, le TOP 5, gli enigmi, i miti smentiti. Anche le foto reali NASA spettacolari vanno bene: usarle quando sono
il punto forte (al massimo 1-2 a settimana), altrimenti ricostruzioni IA.

## NON MANDARE FILE ALL'UTENTE (dal 28/11): pubblicare e basta, poi un breve riepilogo testuale (titoli e orari). Niente SendUserFile.

## 6 SHORT AL GIORNO, PUBBLICATI DA ME (dal 2/12, decisione dell'utente del 28/11)
Da mercoledì 2/12 ogni esecuzione produce **6 Short** e li **pubblica io su YouTube E TikTok** via Metricool
(brand 8287937; YouTube è collegato: youtubeData {title (≤ 70 caratteri, con " #shorts"), type "short", privacy "public",
madeForKids false, category "EDUCATION", tags [...], isAiGeneratedContent true se ci sono immagini IA}; il "text" è la
descrizione YouTube). Un post separato per rete (YouTube e TikTok), stesso video. L'utente NON carica più nulla a mano.
Orari (analisi del 28/11: le uscite del mattino fanno ~40% in più; picco del pubblico alle 16 e alle 10):
| Ora | Slot |
|---|---|
| 09:00 | CURIOSITÀ (IA) |
| 10:30 | STORIA (IA) |
| 12:00 | SPAZIO con foto NASA reali spettacolari (costa ~1 credito: solo voce) |
| 14:00 | MISTERO (IA) |
| 16:00 | lun/gio ENIGMA, mer/sab TOP 5, altri giorni SCIENZA/natura/corpo umano (IA) |
| 18:00 | CURIOSITÀ o MITO SMENTITO (IA, oppure foto reali se forti) |
Budget: ~4 Short IA (~7 cr) + 1-2 economici ≈ 30-32 crediti/giorno (~950/mese). Se il saldo scende sotto 200,
sostituire uno Short IA con uno a foto reali (NASA/archivio) e avvisare l'utente. Animato: solo il mercoledì (+15 cr).
Video già coperti a mano dall'utente su YouTube: tutto fino all'1/12 compreso (TikTok fino all'1/12 programmato da me
alle 10:00, 12:00, 16:00, 19:00). Il primo giorno con 6 Short su entrambe le reti è **mercoledì 2/12**.

## CURIOSITÀ GENERALI (dal 28/11, richiesta dell'utente)
Oltre a storia, mistero e scienza, il canale fa anche **curiosità in generale** (lingua, cibo, oggetti di tutti i giorni,
corpo umano, record, "perché..."). Almeno **3 Short a settimana** sono curiosità: a rotazione prendono il posto di uno dei
tre slot (mai due curiosità lo stesso giorno). Argomenti nella sezione "Curiosità" di topics.md; solo fatti verificati,
le leggende presentate come leggende.

## Formato ANIMATO (dal 28/11: SOLO 1 A SETTIMANA, come prova)
Un solo Short animato a settimana, il **mercoledì** (o il giorno con l'argomento più forte), poi confrontare le views
con gli Short fermi dopo 3 giorni e annotarle in topics.md. Tutti gli altri Short: stile Colosseo con immagini IA ferme.
Il tema ruota, NON solo Roma: lun storia (qualsiasi epoca: Egitto, Grecia, Medioevo, Vichinghi, Rinascimento, guerre...),
mar misteri (navi fantasma, sparizioni, leggende), mer scienza/spazio (astronauti, missioni, scoperte storiche della scienza),
gio storia (personaggi famosi), ven misteri o "miti da sfatare". Gli altri 2 Short del giorno restano a immagini reali.
- Costo massimo ~30 crediti a Short animato: **7 immagini** `gpt_image_2_6` 9:16 (0,75 cr l'una), di cui **3 animate**
  (le scene più d'azione) con `seedance_2_0`, `mode fast`, `480p`, `duration 5`, `generate_audio false`,
  `medias [{role: start_image, value: <job immagine>}]` (5 cr l'una); le altre 3 restano immagini ferme con zoom.
  Max 6 job video in contemporanea (la voce conta): inviare 3 video + voce, poi il resto.
- Prompt immagini: "Photorealistic cinematic film still, <epoca e luogo>, <scena con persone in azione>, vertical composition,
  epic historical movie look, no text". Niente sangue, ferite, nudità. Prompt video: cosa si muove (persone, animali, folla,
  camera lenta), "Realistic motion".
- In `IMG` le clip animate vanno come `NN.mp4` (stesso numero dell'immagine): `build.py` le usa al posto della foto
  (rallenta fino a 2x per riempire la scena). L'ultima scena riusa la clip 1 per il loop.
- Controllare una griglia di fotogrammi (ffmpeg fps=0.5,tile) prima di consegnare: niente volti o cavalli deformati.
- Etichetta: immagini IA → nel testo "Contenuti alterati: Sì" (YouTube) e "contenuto IA" (TikTok, `isAigc: true` in Metricool).
- Esempio funzionante: `specs/anim_auriga.py` (l'atleta più pagato della storia).

## Procedura (una esecuzione = 3 Short)
1. `cd svelarium && bash setup.sh`
2. Leggere `topics.md`: scegliere il primo argomento **non usato** per ciascuna categoria (storia, misteri, scienza).
   Se una categoria è esaurita, aggiungere nuovi argomenti solidi alla lista prima di procedere.
3. Per ciascun argomento scrivere il testo nel **formato corto con loop** (dal 23/11):
   - **30-40 secondi** (~85-110 parole), 10-12 frasi brevi: una scena ogni 2-3 s. (Dati canale 24/11: i migliori
     sono di 45-55 s con 30-38 s di visione media; spazio/scienza e "fatto smentito" rendono di più);
   - prima frase = gancio fortissimo, e il **titolo grande è già nel primo fotogramma**;
   - **niente saluto finale** ("Seguimi su Svelarium" NO): l'ultima frase deve ricollegarsi alla prima
     (es. fine "E dopo seicento anni..." → inizio "Questo libro non lo sa leggere nessuno.");
     l'ultima scena riusa l'immagine e il titolo della prima, così il video riparte senza stacco (`TAIL = 0.25`);
   - **solo fatti consolidati**; teorie come teorie; numeri **in lettere** nel testo per la voce;
   - ogni riga di `LINES` deve iniziare con una **parola normale** (non un numero), e la parola iniziale
     non deve comparire nella riga precedente (allineamento).
4. Immagini: vedi "STILE IMMAGINI" sopra (ricostruzioni IA cinematografiche). Le fonti reali qui sotto servono solo come extra.
   Fonti raggiungibili (Wikimedia/Met/Pexels NON funzionano da qui):
   - **Library of Congress** (storia, luoghi, foto d'epoca e photochrom a colori ~1890-1900, pubblico dominio):
     `https://www.loc.gov/photos/?q=<query>&fo=json&c=20` → `image_url`; versione grande: sostituire
     `.../service/pnp/<coll>/<dir>/<id>v.jpg` con `.../master/pnp/<coll>/<dir>/<id>u.tif` (3000+ px).
     Controllare che il campo diritti dica "No known restrictions".
   - **NASA**: usare `python3 -I fetch_nasa.py <dir> <nasa_id1> <nasa_id2> ...` (salva 01.png, 02.png...).
     Cercare gli id con `https://images-api.nasa.gov/search?q=<query>&media_type=image`
     → `links[0].href` sostituendo `~medium`/`~thumb` con `~orig`.
   - **Yale/IIIF e altre biblioteche** (manoscritti, documenti): manifest IIIF → `<service>/full/!2000,2000/0/default.jpg`.
   - **Europeana**: `python3 -I fetch_europeana.py <dir> "<query>" <indici> ["&qf=DATA_PROVIDER:%22Rijksmuseum%22"]`
     (stampa titolo, fornitore e licenza da citare). Rijksmuseum e SMK hanno moltissimo materiale storico in pubblico dominio.
     Endpoint: `https://api.europeana.eu/record/v2/search.json?wskey=api2demo&query=<q>&reusability=open&media=true`
     → `edmIsShownBy`; usare solo licenze PD/CC0/CC-BY (citare l'autore in descrizione se CC-BY).
   - Se servono comunque immagini IA: Higgsfield `gpt_image_2_6` 9:16 (prompt in inglese, "photorealistic
     cinematic ..., no text"); in quel caso nel video ci sono immagini IA e l'etichetta va messa.
   `build.py` ritaglia da solo qualsiasi formato a 9:16: il ritaglio e lo zoom seguono il punto (fx, fy) di `SCENE_IMG`
   (0 = sinistra/alto, 1 = destra/basso) → per immagini orizzontali puntare fx sul soggetto.
   Se il titolo copre un volto, nello spec: `HEAD_Y = {scena: 1060}` sposta il titolo in basso (sopra i sottotitoli).
   Attenzione alle licenze: ESA/ESO/Hubble sono spesso CC BY 4.0 (citare l'autore); Library of Congress oggi può
   bloccare con verifica anti-bot (non aggirarla: usare altre fonti); Wellcome Collection (IIIF) è CC BY 4.0.
   Nella descrizione indicare la fonte delle immagini reali (es. "Immagini: Library of Congress, NASA").
5. Generare la voce (un'unica richiesta per Short). **Rileggere il testo prima di inviarlo** (refusi = credito sprecato).
6. Scaricare immagini in `work/<slug>/img/01.png..06.png` e voce in `work/<slug>/voice.mp3`.
7. Allineamento: `HF_HUB_CACHE=$PWD/hfcache .venv/bin/python -I align.py work/<slug>/voice.mp3 work/<slug>/words.json`
8. Scrivere `specs/<data>_<slug>.py` (vedi esempi in `specs/`): `LINES` (scena, testo parlato, sottotitolo con `|`, 0),
   `HEAD` (8 scene: titoli grandi, 2 righe, colori w/g/r/c), `SCENE_IMG` (scena -> (img, fx, fy[, z0, z1])), `SONG`
   (`output005.mp3`, `output008.mp3`, `output012.mp3`). I titoli non devono svelare la risposta prima della voce.
   Usare solo caratteri presenti nel font (niente frecce/simboli speciali).
9. Build: `SPEC=specs/<file>.py IMG=work/<slug>/img VOICE=work/<slug>/voice.mp3 WORDS=work/<slug>/words.json OUT=work/<slug>/out .venv/bin/python -I build.py`
10. **Controllo qualità**: estrarre un fotogramma per scena e guardarli. Verificare: durata 28-45 s, primo e ultimo fotogramma uguali (loop),
    titoli leggibili, sottotitoli corretti e a tempo, immagini senza difetti evidenti. Se un controllo fallisce
    e non si riesce a correggere, **non pubblicare** quello Short.
11. **TikTok: programmare IO in Metricool** (dal 24/11, richiesta dell'utente) solo rete `tiktok`, brand `8287937`, con `tiktokData.title`,
    `isAigc false` (immagini reali), agli orari del calendario. Video caricati prima con Higgsfield media_upload (URL cloudfront).
    **YouTube: NON programmare** (lo carica l'utente a mano).
    Copiare i 3 video in `work/consegna/<data>/` con nomi chiari (es. `1_storia_pompei.mp4`).
12. Scrivere `work/consegna/<data>/testi.md` con, per ogni Short: orario consigliato (storia 12:00, scienza 19:00,
    misteri 21:30), titolo YouTube (≤ 70 caratteri, con " #shorts"), titolo TikTok (senza #shorts), descrizione
    (riassunto + "👉 Iscriviti a Svelarium: ogni giorno un segreto svelato." + "Voce generata con IA. Immagini: <fonti>" (aggiungere "e IA" se ci sono immagini IA) + 6-7 hashtag), tag YouTube, e il promemoria:
    se il video contiene immagini IA realistiche → "Contenuti alterati: Sì" (YouTube) / "contenuto IA" (TikTok);
    se le immagini sono tutte reali e solo la voce narrante è sintetica (voce generica, non di una persona reale)
    l'etichetta non è richiesta da YouTube.
13. Inviare all'utente i 3 video e `testi.md` con SendUserFile (status proactive), più un breve messaggio in chat
    con titoli e orari consigliati. Evitare argomenti simili a meno di 3-4 giorni di distanza da quelli recenti.
14. Segnare gli argomenti usati in `topics.md` (data + titolo), committare spec e topics, push sul ramo.
15. Riepilogo finale: 3 titoli, orari, crediti spesi, eventuali problemi.
