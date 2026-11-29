# STORIA (Egitto). Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "Le piramidi non le hanno costruite gli schiavi.", "Le piramidi | NON le hanno costruite | gli SCHIAVI.", 0),
    (2, "Lo raccontano tanti film di Hollywood.", "Lo raccontano | tanti film di Hollywood.", 0),
    (3, "Ma nel millenovecentonovanta, a Giza, un cavallo inciampa in un muretto di mattoni.", "Ma nel 1990, | a Giza, | un cavallo inciampa | in un muretto di mattoni.", 0),
    (4, "Sotto c'era un cimitero: le tombe degli operai delle piramidi.", "Sotto c'era un CIMITERO: | le tombe degli operai | delle piramidi.", 0),
    (5, "Erano sepolti con onore, accanto al loro re, con pane e birra per l'aldilà.", "Erano sepolti con ONORE, | accanto al loro re, | con pane e birra | per l'aldilà.", 0),
    (6, "Gli archeologi hanno trovato anche il loro villaggio: forni per il pane, e ossa di migliaia di animali.", "Gli archeologi | hanno trovato anche | il loro VILLAGGIO: | forni per il pane, | e ossa di migliaia di animali.", 0),
    (7, "Mangiavano carne, venivano curati quando si ferivano, e lavoravano a turni.", "Mangiavano CARNE, | venivano curati | quando si ferivano, | e lavoravano a turni.", 0),
    (8, "Lavoratori pagati in pane e birra, organizzati in squadre.", "Lavoratori PAGATI | in pane e birra, | organizzati in squadre.", 0),
    (9, "E con le loro mani, hanno costruito una meraviglia...", "E con le loro mani, | hanno costruito | una meraviglia...", 0),
]
HEAD = {
    1: [("NON SCHIAVI", 140, "r"), ("chi costruì le piramidi?", 70, "w")],
    2: [("HOLLYWOOD", 150, "w"), ("ci ha mentito", 96, "g")],
    3: [("1990", 200, "g"), ("un cavallo inciampa", 80, "w")],
    4: [("IL CIMITERO", 140, "w"), ("degli operai", 96, "g")],
    5: [("CON ONORE", 150, "g"), ("accanto al re", 90, "w")],
    6: [("IL VILLAGGIO", 130, "w"), ("forni e animali", 90, "g")],
    7: [("CARNE E CURE", 124, "w"), ("lavoro a turni", 90, "g")],
    8: [("PAGATI", 180, "g"), ("in pane e birra", 90, "w")],
    9: [("NON SCHIAVI", 140, "r"), ("chi costruì le piramidi?", 70, "w")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (4, .5, .6, 1.35, 1.2),
             6: (6, .5, .5), 7: (7, .5, .5), 8: (8, .5, .5), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output005.mp3"
TAIL = 0.25
