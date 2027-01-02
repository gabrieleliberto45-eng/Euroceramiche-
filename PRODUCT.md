# PRODUCT.md — Euroceramiche Niscemi

Documento di riferimento per chi lavora sul sito (persone o agenti AI).
Ogni scelta di design e di testo deve poter essere ricondotta a questo file.

## Chi siamo

Rivenditore di ceramiche, piastrelle e arredo bagno di alta qualità a
**Niscemi (CL), Sicilia**. Showroom fisico con ambienti allestiti e campionario
completo. A 15 km da Caltagirone, capitale della maiolica siciliana: la
tradizione ceramica è parte dell'identità del territorio.

## Per chi è il sito

| Pubblico | Cosa cerca | Cosa deve trovare in 10 secondi |
|---|---|---|
| **Privati** che ristrutturano casa o bagno | Ispirazione, rassicurazione, un prezzo indicativo | Collezioni, "come lavoriamo", preventivo gratuito, WhatsApp |
| **Professionisti** (posatori, imprese, architetti, geometri) | Disponibilità, tempi, condizioni dedicate | Listino riservato, consegna in cantiere, campionature, contatto diretto |

Gran parte del traffico arriva **da smartphone**, spesso da Google Maps o da un
link WhatsApp. Il sito è una pagina sola, deve caricare in fretta anche su 4G
e portare a un'azione: **chiedere un preventivo, scrivere su WhatsApp,
venire in showroom**.

## Obiettivi (in ordine)

1. Richieste di preventivo (form → WhatsApp o email)
2. Conversazioni WhatsApp Business
3. Visite in showroom (indirizzo, orari, stato "aperto ora", indicazioni)
4. Fiducia: competenza, materiali veri, persone reali del territorio

## Personalità del brand

**Lusso editoriale, sobrio e serio.** Il tono dei grandi marchi italiani della
ceramica: poche parole, fotografia protagonista, nessun effetto "giocattolo".
Parliamo come un consulente esperto: diretto, cordiale, senza superlativi vuoti.

- Sì: "Portiamo i campioni a casa vostra." "Vi rispondiamo in giornata."
- No: "Soluzioni innovative all'avanguardia per ogni esigenza."

Il registro è il **voi** di cortesia per i testi generali, il **tu** solo nei
pulsanti brevi ("Scrivici su WhatsApp").

## Direzione visiva (versione attuale, dicembre 2026)

Tutto nasce dal **cubo del marchio**: ripetuto diventa un pavimento a cubi (esagoni a tre
facce), e quel modulo torna in ogni grafica: dissolvenze a tessere, foto a esagono, cubo 3D
dei prodotti, stanza degli abbinamenti, sfondo del modulo. Le versioni precedenti sono in `archivio/`.

- **Palette dai materiali**: blu maiolica (#0a1733, #122a5c, #1d428a), Calacatta (#f0ece4),
  travertino (#e3dbcd, #d3c8b5), ottone (#cfa968 sul scuro, #76571f sul chiaro), nebbia (#b0bfd9).
  Mai bianco puro come fondo; l'ottone solo per accenti e azione principale.
- **Caratteri**: Marcellus per i titoli, Hanken Grotesk per i testi (self-hosted).
- **Struttura**: Home, Chi siamo, Arredo bagno, Pavimenti e rivestimenti, Sanitari e
  rubinetteria, Servizi, Contatti + privacy.
- **Home = viaggio in 3D** (WebGL, una sola scena continua guidata dallo scroll). Racconta il
  lavoro per immagini: 1 il cubo di marmi del marchio si apre · 2 il progetto si disegna e si alza ·
  3 lo showroom con le quattro categorie · 4 il furgone consegna attraversando Niscemi al tramonto ·
  5 le piastrelle volano al loro posto · 6 l'arredo si posa e si accende la lampada · 7 l'ultima
  goccia al rallentatore · 8 la stanza vista in assonometria diventa il cubo del marchio, con quattro
  abbinamenti da provare (la scelta passa nel messaggio del preventivo) · poi marchi e modulo.
- **Pagine interne**: ogni testata è uno di quei luoghi, vivo (vasca, piastrelle, rubinetto,
  progetto, paese, cubo).

## Principi di interazione (motion)

- Ingresso: cubo, EUROCERAMICHE, "progettiamo insieme", poi dissolvenza a cubi. Una volta per
  visita; si salta con un tocco.
- Lo scroll sposta il *tempo* del racconto; la telecamera lo insegue con inerzia (molla smorzata,
  velocità massima limitata): è questo che dà il rallentatore fluido anche con uno scroll nervoso.
- Salti lunghi (link, indice): sipario scuro e ripartenza diretta, mai capitoli in accelerazione.
- Se il telefono fatica si abbassa la definizione, mai la fluidità. Nessuna post-produzione.
- I testi sono HTML vero sopra la scena: leggibili, selezionabili, raggiungibili da tastiera.
- Con movimento ridotto, senza WebGL, in orizzontale o senza JavaScript ogni capitolo è una
  sezione ferma con la sua foto.

## Vincoli tecnici

- HTML statico generato da `tools/build.py`; CSS e JS comuni; unica libreria three.js,
  già compilata in `assets/js/viaggio.js` (circa 215 KB compressi): il sito non scarica nulla da altri domini.
- Foto in WebP con caricamento lazy; nessun cookie di terze parti, quindi nessun banner.
- Accessibilità: contrasto AA, focus visibile, target touch ≥ 44 px, form con etichette ed
  errori leggibili dagli screen reader.
- SEO locale: dati strutturati `HomeGoodsStore`, titoli e description con "Niscemi".

## Dati reali (fonte: sito attuale euroceramiche-niscemi.it, ottobre 2026)

- **Ragione sociale**: Euroceramiche di Di Giovanni Donatella · P.IVA 01619090853
- **Indirizzo**: Via Paolo VI, 27 — 93015 Niscemi (CL)
  (la pagina "Servizi" del vecchio sito indica lo showroom al n. 27: da verificare)
- **Telefono**: +39 0933 953210 · **WhatsApp**: +39 391 911 3023 · **Cellulare**: +39 320 351 3244 (da confermare)
- **Email**: infoeuroceramiche@gmail.com · **Instagram**: @euroceramicheniscemi
- **Orari** (da directory online, da verificare): lun–ven 8–13 / 15–20 (da verificare), sab 8:30–13 / 15–20 (scheda Google)
- **Servizi**: progettazione e rendering 3D gratuiti per chi acquista, preventivi
  gratuiti, consegna a domicilio inclusa nel prezzo, assistenza pre e post vendita,
  collaborazione con un team di architetti, appuntamenti dedicati
- **Categorie**: arredo bagno, sanitari e rubinetteria, accessori e illuminazione,
  gres porcellanato, parquet e laminati, rivestimenti e pietre
- **Marchi (23)**: Palombini, Royo, Blue Life, Vica, Eban, Legno Bagno, Global Trade,
  Progetto Idea Stella, Carlo Frattini, Mamoli, Morini, Keller Taps, Gattoni,
  Paffoni, CSA, New Flag, Azzurra, Dado Ceramica, Imola, Herberia, FAP, Faetano, Flab
- **Marchio**: cubo in linea + "EUROCERAMICHE", motto "progettare insieme"

I testi del sito sono riscritti da zero: dal vecchio sito sono presi solo i dati.

## Ancora da fare prima della pubblicazione

- Foto reali dello showroom e dei lavori (le attuali sono stock Pexels)
- Verificare gli orari dal lunedì al venerdì e se il 320 351 3244 è ancora attivo
