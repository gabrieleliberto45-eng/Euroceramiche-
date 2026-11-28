# MITO SMENTITO (storia). Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "I Vichinghi non hanno mai indossato elmi con le corna.", "I Vichinghi | non hanno MAI indossato | elmi con le CORNA.", 0),
    (2, "Gli archeologi hanno trovato un solo elmo vichingo completo.", "Gli archeologi | hanno trovato | un SOLO elmo vichingo | completo.", 0),
    (2, "In Norvegia, nel millenovecentoquarantatré.", "In Norvegia, | nel 1943.", 0),
    (3, "Ed è un semplice elmo di ferro, rotondo, senza corna.", "Ed è un semplice | elmo di ferro, | rotondo, | SENZA CORNA.", 0),
    (4, "Allora da dove arriva questa idea?", "Allora da dove | arriva questa idea?", 0),
    (5, "Arriva dall'Ottocento, dall'opera lirica.", "Arriva dall'Ottocento, | dall'OPERA LIRICA.", 0),
    (5, "Nel milleottocentosettantasei, per l'Anello del Nibelungo di Wagner, un costumista mise le corna sugli elmi dei guerrieri.", "Nel 1876, | per l'Anello del Nibelungo | di WAGNER, | un costumista | mise le corna | sugli elmi dei guerrieri.", 0),
    (6, "Il pubblico le adorò, e da lì finirono ovunque: libri, film, fumetti.", "Il pubblico le adorò, | e da lì finirono ovunque: | libri, film, fumetti.", 0),
    (7, "Elmi con le corna esistevano davvero, ma quasi duemila anni prima dei Vichinghi, e solo per le cerimonie.", "Elmi con le corna | esistevano davvero, | ma quasi 2.000 ANNI PRIMA | dei Vichinghi, | e solo per le cerimonie.", 0),
    (8, "Quindi la prossima volta che vedi un Vichingo con le corna, ricorda...", "Quindi la prossima volta | che vedi un Vichingo | con le corna, | ricorda...", 0),
]
HEAD = {
    1: [("ELMI CON LE CORNA?", 104, "w"), ("FALSO", 170, "r")],
    2: [("UN SOLO ELMO", 130, "w"), ("Norvegia, 1943", 86, "g")],
    3: [("SENZA CORNA", 140, "g"), ("ferro, rotondo", 86, "w")],
    4: [("E ALLORA?", 170, "w"), ("da dove arriva", 90, "g")],
    5: [("1876", 200, "g"), ("l'opera di Wagner", 86, "w")],
    6: [("OVUNQUE", 170, "w"), ("libri, film, fumetti", 80, "g")],
    7: [("2.000 ANNI PRIMA", 116, "c"), ("solo per le cerimonie", 76, "w")],
    8: [("ELMI CON LE CORNA?", 104, "w"), ("FALSO", 170, "r")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (5, .5, .5),
             6: (6, .5, .5), 7: (7, .5, .5), 8: (1, .5, .5, 1.08, 1.0)}
SONG = "output005.mp3"
TAIL = 0.25
