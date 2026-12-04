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
2. Controllare il saldo Higgsfield: sotto 60 crediti fermarsi e avvisare l'utente.
3. Produrre **3 Short** per il primo giorno YouTube libero (vedi "Stato attuale").
4. **Pubblicarli io** via Metricool: YouTube il giorno D, TikTok il giorno D+1, sempre alle **10:00, 12:00, 16:00** (ora di Roma).
5. **NON mandare file all'utente** (niente SendUserFile): l'utente vuole solo che pubblichi. Alla fine un breve riepilogo
   testuale in italiano: titoli, orari, crediti spesi, saldo.
6. Segnare gli argomenti in `topics.md`, aggiornare "Stato attuale" qui sotto, commit e push sul ramo `claude/modest-mayer-6y798h`.
7. La **domenica**: anche la compilation settimanale (compile.py), pubblicata su YouTube come video normale 16:9.
8. Una volta a settimana: analisi delle visualizzazioni (Metricool) e adattamento dello stile (vedi sotto).

## Formato degli Short
- **30-40 secondi**, voce ElevenLabs "Julian" su Higgsfield, **loop** senza saluto finale (l'ultima frase si ricollega alla prima,
  l'ultima scena riusa la prima immagine e il primo titolo).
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

## Slot giornalieri (3 al giorno) — aggiornato il 29/11 su richiesta dell'utente
| Ora | Slot |
|---|---|
| 10:00 | **STORIA o PREISTORIA** (sempre: epoche e luoghi diversi; lun/gio può essere un Enigma, ma NON quello dell'aereo) |
| 12:00 | **SCIENZA o CURIOSITÀ**, scelta in base a quale va meglio (spazio con foto NASA quando possibile; mer/sab: Top 5) |
| 19:00 (era 16:00) | **SCIENZA o CURIOSITÀ**, scelta in base a quale va meglio (anche miti smentiti) |
Regola di scelta: ogni settimana confronto le views medie degli Short di scienza e di curiosità (Metricool) e do più slot
alla categoria che rende di più (es. se curiosità > scienza: 12:00 scienza, 16:00 curiosità + un giorno in più di curiosità).
All'inizio (nessun dato ancora): alternare, un giorno scienza+curiosità, il giorno dopo curiosità+scienza.
Il mistero non ha più uno slot fisso: si usa solo se i dati mostrano che rende (nella storia ci può stare un mistero storico).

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
- YouTube programmato: 29/11 (09:00 fulmine, 12:00 tramonto su Marte, 16:00 Torre di Pisa); 30/11 (10:00 Colosseo buchi,
  12:00 Pilastri, 16:00 Vichinghi); 1/12 (10:00 Ötzi, 12:00 tardigrado, 16:00 faro Flannan); 2/12 (10:00 otturazioni,
  12:00 Earthrise, 16:00 "Ciao" = schiavo); 3/12 (10:00 piramidi non schiavi, 12:00 Io 400 vulcani, 16:00 taschino jeans).
  4/12 (10:00 Annibale 37 elefanti, 12:00 carote viola, 16:00 squali prima degli alberi).
  5/12 (10:00 Uomo di Altamura, 12:00 TOP 5 scoperte per sbaglio, 16:00 cuore 100.000 battiti).
- TikTok programmato fino al 6/12 (6/12: Altamura, Top 5 scoperte, cuore).
- **Prossimo giorno YouTube da produrre: domenica 6/12** (10:00 storia/preistoria, 12:00 scienza/spazio con foto NASA, 16:00 curiosità);
  su TikTok il 7/12. Domenica 6/12: anche la compilation settimanale.
- 4/12: saldo ancora 52,3 → produzione ancora ferma (routine del 2, 3 e 4/12 saltate). Tutti i post fino al 4/12 risultano
  PUBLISHED su Metricool; 5/12 YouTube e 5-6/12 TikTok in attesa. NB: Ötzi e tardigrado sono usciti 2 volte su YouTube
  (28/11 caricati dall'utente, 1/12 da me): non cancellare, ma controllare sempre i titoli già su YouTube prima di programmare.
- 1/12: PRODUZIONE FERMA: saldo Higgsfield 52 crediti (< 60). Sceso da 233 (30/11 sera) a 52 senza mie generazioni:
  il conto Higgsfield è condiviso con altre sessioni dell'utente (es. Riskly News usa Higgsfield per le copertine). Riprendere
  quando l'utente ricarica o rinnova i crediti. Roanoke, polpo e Fossa delle Marianne sono GIÀ su YouTube (caricati dall'utente): non ripubblicarli.
- ATTENZIONE CREDITI: tra il 29/11 sera e il 30/11 mattina il saldo è sceso da 557 a 254 senza mie generazioni
  (forse uso dell'utente su Higgsfield). Avvisato l'utente. Sotto 200: risparmio (foto NASA/reali, meno immagini IA).
- Compilation settimanale del 29/11: programmata su YouTube 29/11 ore 18:00 (9 Short, 6:30 min).
- Saldo Higgsfield al 29/11 dopo la produzione: vedi riepilogo (580 crediti).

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

## Diario dei cambiamenti
- 4/12: dai dati, il terzo slot passa dalle **16:00 alle 19:00** (fascia serale più costante, 16 la più debole); a mezzogiorno
  sempre foto NASA vere quando possibile; storia: preferire Roma/Pompei/grandi miti; enigmi logici ammessi (non l'aereo).
- 27/11: stile "ricostruzioni IA tipo Colosseo" per tutti; foto d'archivio solo ogni tanto.
- 28/11: priorità YouTube Shorts; animati solo 1 a settimana; aggiunte le curiosità; pubblico io anche su YouTube; niente file all'utente.
- 29/11: temi = storia/preistoria + scienza o curiosità scelte in base ai dati (richiesta dell'utente).
- 29/11: 6 Short al giorno erano troppi per il canale giovane → **3 al giorno alle 10, 12, 16**. Tolto l'enigma dell'aereo.
