# Canale nuovo: storie horror a scelta A/B, in INGLESE (deciso con l'utente il 27/12)
- Nome scelto (27/12): **You Chose Wrong**, @youchosewrong_ (libero su YouTube, nessun profilo TikTok trovato; Instagram non controllato). Lo crea l'utente, poi lo collega a Metricool.
  Immagini profilo: job eaab1b19-53fb-46c0-90b6-2dcedb9cad3b (volto) e d6ba8a80-2aa4-4332-9638-99455122d4cc (porte A/B).
  Piano: 4-5 parti in inglese, poi valutare; se non parte, versione italiana "Hai Scelto Male" (~10 crediti per la Parte 1). Parte 2 oltre 60 s (TikTok).
- Separato da Svelarium (che resta in italiano, solo spazio). NON pubblicare queste storie su Svelarium.
- Ispirazione: @paralisisaldormir (spagnolo). Si riusa solo la formula, mai personaggi, storie o grafica loro.
- Formula: "tu" protagonista, un'idea inquietante chiara, colpo di scena, finale con scelta A/B. La parte dopo apre con "A won:" e parte dalla scelta piu' votata
  nei commenti, quindi si scrive SOLO dopo i voti. Ritmo proposto: 2 parti a settimana (~60 crediti l'una). 
- Stile: stop-motion artigianale (feltro, argilla), ombre verde petrolio + luce ambra, sottotitoli in alto, voce ElevenLabs "Onyx" (8911390e-4b59-459b-ba84-19010917e1df).
- Dichiarare sempre i contenuti IA. L'utente vuole vedere il risultato: pubblicare solo dopo il suo ok e quando il canale e' collegato a Metricool.

- **Pubblica l'utente a mano** (27/12): Metricool non accetta un terzo marchio (limite del piano; il marchio vuoto "Yoy" 9333154 non e' collegabile). TikTok @youchosewrong_ attivo,
  canale YouTube da confermare. Io preparo video + testi pronti da copiare (titolo, descrizione, primo commento "A or B?", etichetta IA); l'utente manda link e screenshot di voti e statistiche.
  Parte 1 PUBBLICATA dall'utente la sera del 27/12 su YouTube e TikTok (link non ancora ricevuti). Dal 30/12: contare i voti A/B e scrivere la Parte 2 (oltre 60 s).

## "The Station", Parte 1 (fatta il 27/12, 49 s, 59,4 crediti, NON pubblicata)
Montaggio: `story.py` (tempi e inquadrature della Parte 1 scritti dentro; per la Parte 2 copiarlo). Tempi delle parole: `storie/st1_words.json` -> work/st1/words0.json.
Video finito su Higgsfield: media_id 6a99d600-6ed7-4bcb-b11f-3d7f74b9c937. Voce: job 7126d8af-e200-48ac-ad4a-1ce97366b267.
Guardiano (immagine di riferimento per le parti dopo): job 1b2f4bda-87e4-4ac7-a070-56c81dd51260. Capelli rossi, lentiggini, divisa blu, scarponi con LACCI GIALLI.
Regole: 1 niente biglietti dopo mezzanotte; 2 orologio all'indietro = chiudi gli occhi; 3 i passeggeri del binario 6 non aspettano un treno; 4 mai guardare chi scende (treno delle 3:33);
5 se squilla il telefono e' per te; 6 non sei l'unico guardiano; 7 strappata (da rivelare).
Finale: scende un passeggero con le stesse scarpe, sussurra con la tua voce "Don't turn around. He's right behind you." Dietro c'e' una figura nera altissima col cappello.
Scelta: A guardi il passeggero / B ti giri.
Clip: c07 ecc. minimax-2.3-fast da 6 s; nella clip del viso (c12) buoni solo i primi 2,5 s.

## "The Elevator", Parte 1 (nuovo stile, richiesto dall'utente il 27/12)
L'utente ha mandato un altro reel di @paralisisaldormir (stanza col soffitto che scende a ogni bugia) e ha detto "Devi creare video del genere con questo stile".
**Stile da usare d'ora in poi:** 3D da videogioco narrativo (non piu' pupazzi), luce ciano per la calma e ROSSA per il pericolo, un contatore che scende, 3-4 personaggi con volti
riconoscibili, prima persona all'inizio, un'inquadratura ogni 1,5-3 s, oggetti della storia in primo piano, colpo di scena finale "sei stato tu". Storia, personaggi e testi sempre nostri.
- Montaggio: `.venv/bin/python story.py el1 [--frames]`; la storia sta in `storie/el1.py` (quella vecchia in `storie/st1.py`), tempi delle parole in `storie/el1_words.json`.
- Immagine di riferimento dei personaggi: job 6efa6065-99a3-43cc-916a-21a67f9148f4. Voce Onyx, job 1acef48a-59c3-4f16-a892-df1173870394.
- Immagini i02-i15: 72b7eddc, c580ea5b, d3675eb1, 82362d82, 42954c76, f5dd49f3, 8e33024e, 9a9f1cb6, e04ba1d7, e5de39c6, 8f8f744f, d845ed5a, 959419c3, 3413091c.
- Clip: c01 31951d88, c02 6dbcf80c, c05 d82efea4, c06 87fdae5d, c07 f09308f6, c08 485daadf, c09 c4d653dd, c12 2e1fd21a, c14 9c7e78a8 (c16 = c14 al contrario), c15 baf722e3.
- Durata 61,4 s, -13,7 LUFS. Scelta: A = le mostri l'ultima foto, B = premi il pulsante rosso. Consegnata all'utente, che la pubblica a mano. Saldo Higgsfield dopo: 518,35.

## Regole per i primi 3 secondi (29/12, dalla skill gia' installata `social-media-skills:hook-writer`)
- Scrivere 5-10 aperture con meccanismi diversi (posta in gioco, regola strana, numero preciso, errore, identita'), poi tenere la migliore.
- La prima frase deve gia' contenere la cosa impossibile, non l'ambientazione. Esempio per The Elevator: meglio
  "This elevator doesn't count floors. It counts survivors." che "You wake up in an elevator, with three strangers".
- Deve funzionare anche senza audio: prima immagine = l'oggetto strano (es. il numero rosso), con testo a schermo.
- La storia deve mantenere quello che l'apertura promette. Gli stessi criteri valgono per Svelarium.
- Skill `atharvamhaske/viral-hook-launch` valutata e scartata: fa video di lancio di 7 s in orizzontale da un sito web, non storie.
