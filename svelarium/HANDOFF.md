# HANDOFF Svelarium (leggere SOLO questo all'inizio di ogni esecuzione)

Questo file contiene tutte le regole decise con l'utente. Non serve rileggere la conversazione.
I dettagli tecnici (comandi, build.py, fonti immagini, formati Enigma/Top 5) sono in `PIPELINE.md`: aprirlo solo se serve.

## Canale
- **Svelarium**, "ogni giorno un segreto svelato". Lingua: **italiano**. YouTube Shorts (priorità) + TikTok.
- Temi: **STORIA e PREISTORIA**, **SCIENZA** (lo spazio è scienza) e **CURIOSITÀ in generale**; la proporzione tra scienza e
  curiosità la scelgo in base a quale va meglio. Il mistero solo se rende.
- Varietà: epoche, continenti, tipi di mistero diversi. Mai lo stesso tema o la stessa epoca due volte nella stessa settimana
  (controllare `topics.md`, dove si segnano gli argomenti usati).

## Cosa fare a ogni esecuzione (routine giornaliera, ore 11:23)
1. Leggere questo file e la sezione "Stato attuale" qui sotto.
2. Controllare il saldo Higgsfield. Gli Short con FOTO NASA vere usano Higgsfield solo per la voce (~2,5 crediti):
   si possono fare finché il saldo è sopra 10. Immagini IA solo con saldo sopra 60.
   **Dal 21/12: se il saldo è sotto 10 NON saltare**: fare lo Short con foto NASA e voce gratuita Piper (`voice_piper.py`, vedi Diario 21/12).
3. Produrre **1 Short** per il primo giorno YouTube libero (vedi "Stato attuale"); se la coda copre già 5+ giorni, saltare.
4. **Pubblicarlo io** via Metricool: YouTube giorno D alle **16:00**; TikTok il primo giorno TikTok libero alle **18:00** (orari cambiati il 15/12).
5. **NON mandare file all'utente** (niente SendUserFile). Alla fine un breve riepilogo testuale in italiano.
6. Segnare gli argomenti in `topics.md`, aggiornare "Stato attuale", commit e push sul ramo `claude/modest-mayer-6y798h`.
7. Una volta a settimana: analisi visualizzazioni (Metricool) e adattamento (vedi sotto).

## Formato degli Short
- **25-30 secondi** (dal 21/12, ~65-80 parole, 8-10 frasi brevi; prima erano 30-40 s ma la visione media era 9-21 s),
  voce ElevenLabs "Julian" su Higgsfield, **loop** senza saluto finale (l'ultima frase si ricollega alla prima,
  l'ultima scena riusa la prima immagine e il primo titolo).
- **REGOLA GANCI (29/12):** scrivere 5-10 aperture con meccanismi diversi (skill `social-media-skills:hook-writer`) e tenere la migliore. La prima frase contiene
  la cosa impossibile o personale, MAI una data, un luogo o l'ambientazione (vanno nella seconda). La prima immagine mostra quello che si dice.
- **Gancio fortissimo** nella prima frase, **titolo grande già nel primo fotogramma**.
- Funzionano: numeri enormi paragonati a cose italiane familiari ("600 km, da Milano a Napoli"), spazio, Top 5,
  miti smentiti, Roma/Colosseo, misteri. Titoli veri, una o due parole in MAIUSCOLO, un'emoji, con " #shorts" su YouTube.
- **Solo fatti veri**, leggende presentate come leggende. Notizie recenti verificate con WebSearch.
- Stile immagini (preferito dall'utente): **ricostruzioni cinematografiche fotorealistiche IA** come il primo video del
  Colosseo (gpt_image_2_6, 9:16, persone e scene vive che illustrano ogni frase), immagini ferme con zoom.
  Foto NASA vere quando sono spettacolari (lo slot spazio): costano quasi zero e vanno bene (Olympus Mons è il record).
- Animati (seedance): **solo 1 a settimana** (mercoledì) come prova; non hanno dimostrato di fare più visualizzazioni.
- Etichette: immagini IA → YouTube `isAiGeneratedContent: true`, TikTok `isAigc: true`. Foto reali + voce IA → false.
- Controllo qualità obbligatorio (griglia fotogrammi) prima di pubblicare.

## Slot giornaliero (dal 5/12, richiesta dell'utente: 1 Short al giorno nell'orario che rende di più)
- **1 Short al giorno alle 16:00** su YouTube e 1 al giorno alle 18:00 su TikTok (dal 16/12; prima 12:00).
- Tema: **SPAZIO / pianeti / Sistema Solare con FOTO NASA vere** (i più visti: Olympus Mons 4.827, Earthrise 4.475;
  l'utente lo ha confermato). SOLO spazio/pianeti/Sistema Solare/SpaceX (regola utente 10/12), nessun'altra categoria.
- Orario: le 12 sono la stima migliore ma non è certo (pochi dati, e a mezzogiorno erano usciti proprio gli Short NASA).
  Se l'utente approva, fare una prova alternando 12:00 e 19:00 con Short di spazio e confrontare dopo 7 giorni.

## LIBERTÀ DI MIGLIORARE (regola dell'utente)
Posso **migliorare e cambiare lo stile dei video in base a quello che performa meglio**: argomenti, titoli, ganci, durata,
tipo di immagini (IA, foto reali, animate), musica, grafica, orari e anche il numero di Short al giorno.
Ogni settimana guardo i dati (Metricool: YTVV17 titolo, YTVV02 data e ora, YTVV06 views, YTVV08 durata media) e sposto il
lavoro verso quello che rende di più. Ogni cambiamento importante va scritto qui sotto in "Diario dei cambiamenti" con il motivo,
e va comunicato all'utente in una riga nel riepilogo.

## Divieti e vincoli
- Metricool: solo il brand **8287937 (Svelarium)**. MAI il brand `riskly63`.
- Mai chiedere chiavi API in chat; non aggirare protezioni anti-bot; i pagamenti li fa l'utente.
- Non cancellare o ricaricare uno Short già uscito solo perché parte lento (YouTube lo valuta in 24-72 ore).
- Salvare sempre il lavoro nel repository (commit e push).

## Strumenti (riassunto)
- Higgsfield: immagini `gpt_image_2_6` 9:16 (0,75 cr, max 8 job insieme, batch max 12); voce `text2speech_v2` elevenlabs,
  voice_id `95429266-c0ac-4137-a209-63b8812b0f23`, use_unlim false; video `seedance_2_0` fast 480p 5 s (5 cr).
- Upload per Metricool: Higgsfield `media_upload` → curl PUT con header `If-None-Match: *` → `media_confirm` → URL cloudfront.
- Montaggio: `align.py` (faster-whisper) poi `build.py` con uno spec in `specs/` (esempi recenti: `specs/2026-11-29_*.py`).
  Ogni riga di LINES inizia con una parola normale, non presente nella riga precedente.
- Budget: ~20 crediti al giorno con 3 Short (piano ~1.010 crediti/mese).

## Stato attuale (aggiornare a ogni esecuzione)
- **22/12 sera (richiesta utente: "crea video per un mese intero uno al giorno... programma senza chiedermi nulla"): MESE COMPLETO.**
  30 Short nuovi (id dMMDD in `month.py`). YouTube 16:00, uno al giorno dal 26/12 al 24/1. TikTok 18:00: stesso video e stesso giorno
  dal 28/12 al 24/1, poi 25/1 (cadere in Giove) e 26/1 (senza tuta). Saldo Higgsfield 648,75 (speso ~351 su 1000).
  **Prossimo giorno libero: YouTube 25/1/2027, TikTok 27/1/2027.** Fino a circa il 19/1 la routine NON deve produrre: solo controllare
  che i post escano e leggere i dati.
  Registro: 23/12 produzione saltata (coda piena), 0 crediti; i post del 22/12 risultano pubblicati (YouTube anni su Marte, TikTok Saturno).
  24/12: saltata (coda piena), 0 crediti; pubblicati i post del 23/12 (YouTube buco nero, TikTok piu' alto).
  25/12: saltata (coda piena), 0 crediti; pubblicati i post del 24/12 (YouTube salto sulla Luna, TikTok anni su Marte).
  26/12: saltata (coda piena), 0 crediti; pubblicati i post del 25/12 (Webb su YouTube e TikTok).
  27/12: saltata (coda piena), 0 crediti; pubblicati i post del 26/12 (YouTube Giove, TikTok salto sulla Luna).
  28/12: saltata (coda piena), 0 crediti; pubblicati i post del 27/12 (YouTube spazio senza tuta, TikTok buco nero). Saldo 518,35 (letto il 27/12 sera, dopo The Elevator).
  29/12: saltata (coda piena), 0 crediti; pubblicati i post del 28/12 (Terre dentro Giove su YouTube e TikTok). Stasera primo test animato a02.
  29/12 sera (utente: "usalo anche per i video svelarium se li migliora"): controllati gli inizi dei video in coda dal 30/12 al 24/1. Rifatti i 3 che partivano
  da una data o da un luogo: 30/12 Artemis ("Nessun essere umano è mai andato così lontano"), 1/1 Cerere ("Un prete, a Palermo, ha scoperto un pianeta"),
  7/1 Galileo ("Quattro puntini hanno tolto la Terra dal centro dell'Universo"). Sostituiti su YouTube e TikTok, stessi orari e uuid. Gli altri erano già forti.
  30/12: saltata (coda piena), 0 crediti; pubblicati i 4 post del 29/12 (FERMO e test animato a02, su YouTube e TikTok). Oggi esce Artemis con il nuovo inizio.
  31/12: saltata (coda piena), 0 crediti; pubblicati i post del 30/12 (Artemis con il nuovo inizio, su YouTube e TikTok). Oggi esce Capodanno nello spazio.
  1/1: saltata (coda piena), 0 crediti; pubblicati i post del 31/12 (Capodanno nello spazio, YouTube e TikTok) e Cerere/Palermo di oggi su YouTube. Domani esce anche il test animato a01.
  2/1: saltata (coda piena), 0 crediti; pubblicato anche il post TikTok del 1/1 (Cerere/Palermo). Oggi escono Perielio e il test animato a01. Domani analisi settimanale.
  Analisi settimanale 27/12 (Metricool; Webb 25/12 e Giove 26/12 non ancora nei dati YouTube): iscritti 261 (250 il 21/12).
  YouTube, 8 Short dal 16 al 24/12: media ~1.390 views (1.004-1.832), 7-15 s visti; e' la base "vecchia grafica" per il confronto.
  Migliore dal 12/12: "a PIEDI fino alla Luna" 5.016. Piu' deboli: buco nero 1.004 (8 s), razzo 1.042 (7 s).
  TikTok, 10 video dal 17 al 26/12: media ~290 views (127-558), molto sotto i due picchi "a PIEDI fino alla Luna" 3.711 e
  "Quanto PESERESTI su Giove" 3.447. Indizio (pochi dati): vanno meglio le domande personali con un numero.
- **Canale nuovo in inglese (storie horror A/B)**: vedi `storie/STORIE.md`. La routine giornaliera di Svelarium NON se ne occupa. Saldo Higgsfield 454,45 al 29/12 notte (dopo The Elevator 2).
- **2 test animati (cartone 3D), in piu' rispetto allo Short del giorno**: `a02` "E se i pianeti fossero persone" YouTube 29/12 19:30, TikTok 20:30;
  `a01` "E se il Sole sparisse adesso" (alieno mascotte) YouTube 2/1 19:30, TikTok 20:30. DA FARE dal 5/1: confrontare views, durata media
  e commenti con gli Short del mese (tenere conto dell'orario diverso); se vanno meglio, farne una serie. Costo ~35 crediti l'uno.
- **MOTORE 2** (usare questo per i nuovi video): scrivere il video in `month.py` (VIDEOS), voce in `work/m/ID/voice.mp3`, poi
  `HF_HUB_CACHE=$PWD/hfcache .venv/bin/python -I align_batch.py work/m/ID`, `.venv/bin/python build2.py ID --frames` (guardare la griglia),
  `.venv/bin/python build2.py ID`. Massimo 3-4 montaggi insieme (memoria). Clip animate: Higgsfield `minimax_hailuo`, variant
  `minimax-2.3-fast`, 6 s, resolution "768", start_image = job_id dell'immagine (~4 crediti).
  `work/` non e' nel repository: in un container nuovo vanno riscaricati immagini, clip e voci (Higgsfield le conserva).
- IA dichiarata in tutti i post (isAiGeneratedContent/isAigc). Eccezione: 17/1 "faccia su Marte" su YouTube, solo foto vere + voce IA (scritto in descrizione).
- Coda YouTube (tutti alle 12:00): 5/12 QUANTO PESERESTI SU GIOVE (primo con lo stile nuovo), 6/12 Giove Grande Macchia Rossa, 7/12 impronta Aldrin,
  8/12 cuore di Plutone, 9/12 Uomo di Altamura, 10/12 cuore 100.000 battiti, 11/12 Top 5 scoperte per sbaglio,
  12/12 Quanto ci metteresti ad arrivare su MARTE (uuid -1132893774389229504), 13/12 a PIEDI fino alla Luna (uuid 2690882506055107963),
  14/12 stella più vicina/Proxima (uuid -684215271035418424, PRIMO con invito a iscriversi nella voce),
  15/12 messaggio da MARTE (uuid 3746795459902328813), 16/12 VENERE giorno > anno (uuid -8690569980184016688),
  17/12 Falcon 9 riusato (uuid -1126561247685819857), 18/12 SOLE sparisse (uuid -22168651970427782),
  19/12 SATURNO perde gli anelli (uuid -7981699153497145081), 20/12 più ALTO nello spazio (uuid 6478756596435798435).
- Coda TikTok (tutti alle 12:00): 5/12 carote, 6/12 Top 5, 7/12 Giove, 8/12 impronta, 9/12 Plutone, 10/12 Annibale,
  11/12 squali, 12/12 Altamura, 13/12 cuore, 14/12 peso su Giove, 15/12 Marte (uuid 700227539591449282), 16/12 Luna a piedi (uuid -6587276737025523113), 17/12 Proxima (uuid -2223891803864218492),
  18/12 messaggio Marte (3505301230292324109), 19/12 Venere (3734825616094020858), 20/12 Falcon 9 (-3782275426695299015),
  21/12 Sole (-5686392496386454278) [12/12 e 13/12 vuoti: Altamura e cuore messi in bozza], 22/12 Saturno (8569173478335858052), 23/12 più alto (611316091270743494).
- 21/12 (sera, richiesta utente "analizza il canale e procedi creando altri contenuti"): fatti 3 Short con VOCE PIPER GRATUITA (0 crediti):
  YouTube 16:00 → 22/12 Quanti ANNI avresti su Marte (uuid 2261937098688316039), 23/12 prima FOTO di un BUCO NERO (3528993378821818244),
  24/12 Quanto in ALTO salteresti sulla Luna (6135201368823058310). TikTok 18:00 → 24/12 Marte anni (390445747751373895),
  25/12 buco nero (-3324728449334755139), 26/12 salto (-727972080993417205). Il 21/12 YouTube è rimasto vuoto.
- 22/12 (routine, voce Piper, 0 crediti, saldo 0,15): Webb, il regalo di NATALE da 10 miliardi → YouTube 25/12 16:00 (uuid -7014194893161280461),
  TikTok 25/12 18:00 (5703875023059763241); per farlo uscire a Natale, il buco nero su TikTok è spostato dal 25/12 al 27/12 (stesso uuid).
- Storico: Saldo Higgsfield 0,15 al 16/12 (prima: 4,5 al 13/12) (~3,5 crediti a voce; 16,75 spesi per il pilota "Leo nel tempo").
  Con la coda che copre 5+ giorni la routine salta la produzione fino a circa il 16/12. 14/12: produzione saltata (coda 15-20/12), 0 crediti. 15/12: saltata (coda 16-20/12), 0 crediti. 16/12: NON prodotto lo Short del 21/12: saldo Higgsfield 0,15 (serve ricarica, regola: sopra 10). 17/12: saltata di nuovo, saldo 0,15. 18/12: saltata, saldo 0,15. 19/12: saltata, saldo 0,15. 20/12: saltata, saldo 0,15 (da domani 21/12 YouTube senza Short). 21/12: saltata, saldo 0,15.
- 8/12: voce di 46 s accelerata con atempo=1.15 → 40 s (va bene). Prossimo tema in lista: messaggio da Marte 3-22 min / rover che guidano da soli, poi Starship, Sole che sparisce (8 min).
- Notizia vera utile: Voyager 1 a un giorno luce dalla Terra (NASA, 17/11/2026; foto NHQ20261117xxxx).
- Trucco: un'immagine NASA piccola (es. Terra vista da Marte 657 px) si mette su una tela nera 1440x2560 con ffmpeg pad,
  così resta un "puntino" nitido invece di uno zoom sgranato.
- Ötzi e tardigrado sono usciti 2 volte su YouTube (28/11 utente, 1/12 io): controllare i titoli prima di programmare.
- PRIORITÀ TEMI (richiesta utente 6/12): Musk/SpaceX, Sistema Solare, come viaggia la luce, quanto tempo serve,
  viaggi spaziali (lista in topics.md). Sempre titolo a domanda + "tu".
- Idee spazio pronte (foto NASA): anelli di Saturno che spariscono (Cassini), Terra vista da Saturno 2013,
  Apollo 13, Gagarin 108 minuti, astronauti si allungano nello spazio, Venere (Magellan), Europa e il suo oceano.

## Analisi dati dell'11/12 (YouTube, Short dal 20/11 all'8/12, dati Metricool)
- Iscritti 216 (147 il 30/11): ~6 al giorno. Circa 150.000 views totali, 97% dal feed Shorts, 1,7% dalla ricerca.
- Record assoluto: "Quanto PESERESTI su Giove?" 25.720 views, 344 like (5/12). Poi "Questa foto NON doveva esistere" 7.181,
  Macchia Rossa 5.618, Olympus Mons 4.844, Colosseo tetto 4.450, Pompei 4.000. Lo spazio rende più della media.
- Formato vincente: domanda personale con "TU" + numero confrontabile ("quanto peseresti"). Ripeterlo in serie.
- Punto debole: durata media vista 9-21 s su Short di 35-40 s (~35-45%). Provare Short da 25-30 s.
- Gli enigmi fanno molti commenti (25, 19, 10): negli Short di spazio chiudere con una domanda nei commenti (testo/primo commento).
- Alcuni video hanno come titolo solo una data ("22 novembre 2026", "23 novembre", "25 novembre"): da rinominare a mano in YouTube Studio.

## Analisi dati del 4/12 (YouTube, views per fascia oraria, ora di Roma)
- 12-13: media ~2.550 (Olympus Mons 4.827, Earthrise 4.475, Pompei 3.644) → la fascia migliore, soprattutto con FOTO NASA vere.
- 9-10: media ~2.180 (Colosseo tetto 4.241, Colosseo buchi 2.652).
- 18-21: media ~2.070, la più costante (mai sotto 1.260; enigma pecore 3.057).
- 14-17: media ~1.930, la più debole (Pisa 1.523, Vichinghi 1.262, Ciao 967).
- Argomenti top: foto NASA vere, Roma/Colosseo/Pompei, enigmi logici, miti smentiti famosi. Deboli: etimologia (Ciao),
  preistoria poco nota (otturazioni 574), maschera peste, tramonto su Marte.
- TikTok: quasi tutto 200-350 views, tranne Earthrise 4.513: anche lì la foto NASA vera vince.

- SOLO gli Short pubblicati da me (YouTube, dati Metricool al 4/12, aggiornati fino al 2/12): 10:00 → fulmine 2.168,
  Colosseo buchi 2.652, otturazioni 574 (media ~1.800); 12:00 → Earthrise 4.475 (93 like), Marte 1.130 (media ~2.800);
  16:00 → Pisa 1.523, Vichinghi 1.262, Ciao 967 (media ~1.250, la peggiore). Enigma pecore dell'utente alle 19:32: 3.057.
  TikTok (miei): Earthrise 4.513, Baia 889, tutti gli altri 220-360 a qualunque ora.

## Analisi canali di spazio/scienza italiani (5/12, pagine pubbliche YouTube)
- Orari dei concorrenti NON ricavabili (le pagine pubbliche danno solo la data). Studi generali (Buffer 1,8M video,
  Adobe): Shorts migliori 16-19, venerdì e weekend. I nostri dati: spazio alle 12 meglio (pochi casi).
- Stile che rende: titolo-DOMANDA o "cosa succederebbe se" (Geopop "Se smettessimo di lavarci i denti" 451K;
  Link4Universe "Perché Plutone non è più un pianeta?" 156K, "Come gli alieni leggerebbero i nostri messaggi?" 155K),
  MITI SMENTITI/bufale (Geopop 214K, "diamanti NON sono rari" 223K), confronti di scala che coinvolgono "TU"
  ("Se voi foste grandi come un acaro" 92K), rompicapi (monete 178K). Notizie/eventi del cielo (Superluna, Leonidi): 2-4K.
- Da applicare: titoli a domanda o "E se...", spazio + "tu" (cosa ti succederebbe su Giove), miti dello spazio smentiti.

## Diario dei cambiamenti
- 22/12: **stile nuovo (motore 2)**: titoli grandi Montserrat Black, contatori di numeri, confronti di grandezza, scene IA in movimento alternate
  a foto vere, sottotitoli a parole evidenziate, bollino ISCRIVITI, transizioni rapide, domanda finale facile. Voce ElevenLabs. Confrontare
  dal 2/1 views e durata media con gli Short vecchi (media 1.000-2.300 views, 7-13 s visti).
- 22/12: **test animati** richiesti dall'utente (a01, a02), in orario serale separato per non rubare lo spazio allo Short delle 16:00.
- 21/12: **voce gratuita Piper** (it_IT-paola-medium, locale, 0 crediti) quando il saldo Higgsfield è sotto 10, invece di saltare
  la produzione (l'utente: "procedi creando altri contenuti"). Comando: `bash setup.sh; .venv/bin/pip install piper-tts`; modello in
  `work/piper/` (scaricato da huggingface.co/rhasspy/piper-voices it/it_IT/paola/medium); voce dallo spec con
  `.venv/bin/python voice_piper.py SPEC OUT.wav 0.9` (setup.sh installa Piper e scarica la voce). Piper pronuncia male alcune parole
  ("lassù", "nonno", "gas rovente", "salta mentre"): controllare la trascrizione di align.py e riformulare. Se l'utente ricarica,
  tornare alla voce ElevenLabs (più naturale). Confrontare le views degli Short Piper (22-26/12) con quelli ElevenLabs.
- 21/12 analisi (Metricool, YouTube): iscritti 250 (+~5/giorno). Ultimi Short 1.000-2.300 views (Saturno 1.249, Sole 1.628,
  Falcon 1.032, Venere 1.800, banconote 2.291, Marte msg 1.696), Luna a piedi 5.000. Durata media vista 7-13 s su ~27 s.
  TikTok: Luna a piedi 3.290, Giove 3.063, Marte 733; Falcon 9 solo 101, Proxima 234 → SpaceX/razzi rende poco, la serie
  "Quanto… TU" su Luna/pianeti rende di più. La notizia banconote (2.291 YT, 16 commenti) è andata sopra la media.
- 11/12: analisi dati + via libera dell'utente a tutte le migliorie (sempre e solo spazio/pianeti/Sistema Solare/SpaceX):
  1) **Short da 25-30 s** (~65-80 parole). Atempo massimo 1.1: se la voce supera 30 s, accorciare il testo, non accelerare.
  2) **Serie "Quanto… TU?"** (formato del record Giove 25.720 views): domanda personale + numero confrontabile,
     titolo "Quanto/Quanti … su X? + emoji + #shorts". Alternare: 4 Short su 7 della serie, 3 "fatto incredibile" spazio/SpaceX.
  3) **Gancio nei primi 2 s**: la prima frase È la domanda del titolo, poi subito il numero sorpresa entro i 5 s.
  4) **Commenti**: descrizione YouTube e testo TikTok chiudono con una domanda semplice a cui si risponde con un numero
     o una parola ("Tu quanto peseresti? 👇"); stessa domanda anche in firstCommentText.
  5) Invito a iscriversi resta (penultima frase, breve: "Iscriviti per il prossimo segreto.").
  7) Applicato SUBITO (richiesta utente 11/12): i 9 Short YouTube 12-20/12 e i TikTok 15-23/12 sostituiti con versioni
     da 24-27,5 s fatte con `trim.py` (taglia frasi dalla voce già fatta, 0 crediti; spec in specs/*_corto.py).
     Descrizioni con domanda a risposta facile (SÌ/NO o un numero) e firstCommentText su YouTube (Metricool lo accetta).
     Trucco utile anche in futuro: se uno Short viene lungo, `python3 -I trim.py SPEC VOICE WORDS 1,2,4,... OUTDIR </dev/null`.
  6) Tolti dalla coda TikTok (messi in BOZZA su Metricool, recuperabili) Altamura 12/12 e cuore 13/12: non sono spazio.
- 10/12: richiesta utente: **SOLO spazio, pianeti, Sistema Solare, SpaceX** — nessun'altra categoria (niente storia, enigmi,
  corpo umano, animali). Sostituisce la regola "max 1 su 4 storia/enigma". SpaceX solo con foto NASA (KSC/NASA HQ), mai Flickr SpaceX.
- 9/12: decisione dell'utente: **invito a iscriversi SÌ** (obiettivo 500 iscritti per il Programma partner, ora ~205),
  **video lunghi NO**. Dal prossimo Short: penultima frase della voce breve, es. "Se ti piacciono questi segreti, iscriviti."
  (max 6 parole, prima della frase finale che chiude il loop) + in descrizione "👉 Iscriviti a Svelarium". Gli Short già
  in coda non si rifanno. Dopo 7-10 giorni confrontare iscritti guadagnati con/senza invito (Metricool) e decidere se tenerlo.
- 5/12: stile nuovo da SUBITO (richiesta utente): titolo a domanda/"E se", chi guarda protagonista ("tu"), foto NASA.
- 5/12: su richiesta dell'utente **1 Short al giorno alle 12:00**, tema spazio con foto NASA (non serve Higgsfield
  per le immagini). Spostati i post già programmati per averne uno al giorno.
- 4/12: dai dati, il terzo slot passa dalle **16:00 alle 19:00** (fascia serale più costante, 16 la più debole); a mezzogiorno
  sempre foto NASA vere quando possibile; storia: preferire Roma/Pompei/grandi miti; enigmi logici ammessi (non l'aereo).
- 27/11: stile "ricostruzioni IA tipo Colosseo" per tutti; foto d'archivio solo ogni tanto.
- 28/11: priorità YouTube Shorts; animati solo 1 a settimana; aggiunte le curiosità; pubblico io anche su YouTube; niente file all'utente.
- 29/11: temi = storia/preistoria + scienza o curiosità scelte in base ai dati (richiesta dell'utente).
- 29/11: 6 Short al giorno erano troppi per il canale giovane → **3 al giorno alle 10, 12, 16**. Tolto l'enigma dell'aereo.

## Pilota "Leo nel tempo" (13/12) - NON per Svelarium
- Idea dell'utente: viaggiatore del tempo (ragazzo con felpa verde e zaino) che interagisce con epoche passate.
- Spec: specs/2026-12-13_leo_egitto.py (Giza 2560 a.C., 29 s). Personaggio di riferimento: job Higgsfield
  54b55f0f-046a-4b66-ab7c-d072643048a4 (passarlo in medias role image_references per tenerlo coerente).
- Video: https://d2ol7oe51mr4n9.cloudfront.net/user_3MT4qmaPpgvSNd8nkqRNcId7PBM/1d71576d-5e26-4f08-80a5-afe5ce4c007d.mp4
- Non programmato: aspetta la decisione dell'utente (nuovo canale o no). Contenuto IA -> etichette IA true.
- Prova animata: minimax_hailuo variant minimax-2.3-fast, 6 s, 768p, start_image = immagine della scena -> 4 crediti a clip,
  resa buona (si gira, sorride, faccia coerente). Clip: job d1540a36-5022-46af-94ca-46a5d1f0d7d2.
  Video completo animato = 7 clip = ~28 crediti: serve una ricarica.

## 15/12 - Short cancellati dall'utente
- L'utente ha cancellato gli ultimi 2 Short YouTube (probabilmente 13/12 Luna "a piedi" e 14/12 Proxima, serie "Quanto ci metteresti")
  perché avevano ~7 visualizzazioni in 2 giorni. Le versioni TikTok sono ancora in coda (16 e 17/12).
- Ipotesi: 3 Short di fila con lo stesso schema "Quanto ci metteresti…" (Marte, Luna, Proxima). Non mettere più di 1 Short della
  stessa serie ogni 2-3 giorni; alternare con temi "wow" visivi (Giove 30k, foto Terra 7k, tempesta 6,8k).
- Consiglio dato all'utente: non cancellare gli Short lenti (non aiuta il canale e a volte ripartono dopo giorni).
- 15/12, su richiesta dell'utente ("magari anche gli orari"): Metricool best time YouTube = picco alle 16:00 tutti i giorni
  (mar-gio ~12.000 contro ~9.000 alle 12:00); TikTok = picchi alle 10, 12 e 18. Spostati tutti i post in coda:
  YouTube 16-20/12 alle 16:00, TikTok 16-23/12 alle 18:00 (il 15/12 era già uscito alle 12:00). Confrontare dopo 7 giorni.
- 15/12, richiesta dell'utente: Short-notizia "Le NUOVE banconote in euro" (BCE 14/12, Fiumi e uccelli) uscito alle 16:25
  YouTube (uuid -5280457414206863345) e 16:30 TikTok (uuid 6966987978200139901). Spec specs/2026-12-15_banconote.py.
  Foto uccelli da iNaturalist (API api.inaturalist.org, photo_license=cc0,cc-by: ottima fonte libera; Wikimedia Commons dà 429).
  Saldo Higgsfield dopo la voce: circa 1 credito. SERVE RICARICA per lo Short del 21/12.
- Confrontare: notizie di attualità (banconote) contro spazio. Se le notizie vanno bene, proporre 1 notizia a settimana.
- v2 su richiesta dell'utente ("non fai vedere le banconote?"): bozzetti ufficiali BCE dalla pagina
  ecb.europa.eu/euro/banknotes/future_banknotes/selected-design (immagini ../shared/img/banknote-design-proposal-h-*.jpg).
  Condizioni BCE: solo uso informativo/giornalistico, immagini intere e non modificate, identificabili come proposte, citare la BCE.
  Per le notizie, mostrare SEMPRE l'oggetto della notizia (l'utente lo vuole vedere).
