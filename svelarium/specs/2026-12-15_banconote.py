# Notizia 14/12/2026: la BCE sceglie il design delle nuove banconote (tema "Fiumi e uccelli", Atelier Goppel-Toperngpong).
# Fonti: Adnkronos 14/12, greenMe 15/12 (10 € martin pescatore, 20 € gruccioni, 50 € cicogna bianca; quasi 10 milioni di voti;
# circolazione inizio anni Trenta; le attuali restano valide). Fuori dalla regola "solo spazio": richiesto dall'utente.
# v2 (richiesta utente): bozzetti BCE interi e non modificati su sfondo scuro, con scritta 'Bozzetto della BCE (proposta grafica) - Fonte: BCE'
# (condizioni BCE: solo uso informativo/giornalistico, niente modifiche, citare la BCE). Foto uccelli iNaturalist CC BY/CC0. Immagini in IMG=img2.
LINES = [
    (1, "Ieri l'Europa ha scelto le nuove banconote in euro.", "Ieri l'Europa ha scelto | le nuove banconote in euro.", 0),
    (2, "Per la prima volta dal duemiladue cambia tutto: il tema sono fiumi e uccelli.",
     "Per la prima volta dal 2002 | cambia tutto: | il tema sono fiumi e uccelli.", 0),
    (3, "Sui dieci euro ci sarà il martin pescatore.", "Sui 10 euro | ci sarà il martin pescatore.", 0),
    (4, "20 euro: una colonia di gruccioni.", "20 euro: | una colonia di gruccioni.", 0),
    (5, "50 euro: la cicogna bianca.", "50 euro: | la cicogna bianca.", 0),
    (6, "Hanno votato quasi dieci milioni di europei.", "Hanno votato | quasi 10 milioni di europei.", 0),
    (7, "Arriveranno all'inizio degli anni Trenta, e quelle di oggi resteranno valide.",
     "Arriveranno all'inizio degli anni '30, | e quelle di oggi | resteranno valide.", 0),
    (8, "Iscriviti a Svelarium.", "Iscriviti a Svelarium.", 0),
    (9, "Quale uccello metteresti tu? Scrivilo nei commenti.", "Quale uccello metteresti TU? | Scrivilo nei commenti.", 0),
]
HEAD = {
    1: [("NUOVI EURO", 150, "g"), ("scelti ieri", 80, "w")],
    2: [("FIUMI", 150, "c"), ("e UCCELLI", 110, "w")],
    3: [("10 €", 170, "g"), ("martin pescatore", 76, "w")],
    4: [("20 €", 170, "g"), ("gruccioni", 86, "w")],
    5: [("50 €", 170, "g"), ("cicogna bianca", 80, "w")],
    6: [("10 MILIONI", 140, "c"), ("di voti", 86, "w")],
    7: [("ANNI '30", 150, "g"), ("le vecchie restano valide", 60, "w")],
    8: [("ISCRIVITI", 140, "r"), ("ogni giorno un segreto", 66, "w")],
    9: [("E TU?", 170, "c"), ("quale uccello?", 86, "w")],
}
SCENE_IMG = {1: (1, .5, .5), 2: (2, .58, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (5, .5, .5),
             6: (6, .5, .5), 7: (7, .5, .5), 8: (1, .5, .5), 9: (8, .66, .5, 1.0, 1.15)}
SONG = "output012.mp3"
TAIL = 0.25
