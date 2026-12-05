# SPAZIO (foto NASA vere, Apollo 11). Immagini: NASA (pubblico dominio).
LINES = [
    (1, "La foto più famosa di un'impronta sulla Luna non è di Neil Armstrong.", "La foto più famosa | di un'impronta sulla Luna | NON è di | NEIL ARMSTRONG.", 0),
    (2, "Appartiene a Buzz Aldrin, il secondo uomo a scendere, il venti luglio millenovecentosessantanove.", "Appartiene a | BUZZ ALDRIN, | il secondo uomo a scendere, | il 20 luglio 1969.", 0),
    (3, "Fu lui a fotografarla apposta, per studiare com'era fatto il suolo lunare.", "Fu lui a fotografarla | APPOSTA, | per studiare | il suolo lunare.", 0),
    (4, "Ma c'è di più: quasi tutte le foto dell'Apollo undici mostrano Aldrin.", "Ma c'è di più: | quasi TUTTE le foto | dell'Apollo 11 | mostrano ALDRIN.", 0),
    (5, "Perché la macchina fotografica ce l'aveva Armstrong.", "Perché la macchina fotografica | ce l'aveva | ARMSTRONG.", 0),
    (6, "Quell'impronta però è ancora lì.", "Quell'impronta però | è ANCORA LÌ.", 0),
    (7, "Sulla Luna non soffia vento e non piove: potrebbe restare per milioni di anni.", "Sulla Luna | non c'è vento | né pioggia: | può restare | MILIONI DI ANNI.", 0),
    (8, "Allora, di chi è l'impronta più famosa della storia?", "Allora, | di chi è | l'impronta più famosa | della storia?", 0),
]
HEAD = {
    1: [("NON È DI", 120, "w"), ("ARMSTRONG", 140, "r")],
    2: [("BUZZ ALDRIN", 140, "g"), ("20 luglio 1969", 90, "w")],
    3: [("FOTOGRAFATA", 130, "w"), ("apposta", 100, "g")],
    4: [("QUASI TUTTE", 130, "w"), ("le foto sono di Aldrin", 74, "g")],
    5: [("LA MACCHINA", 130, "w"), ("ce l'aveva Armstrong", 80, "c")],
    6: [("ANCORA LÌ", 160, "g")],
    7: [("MILIONI", 170, "r"), ("di anni", 110, "w")],
    8: [("NON È DI", 120, "w"), ("ARMSTRONG", 140, "r")],
}
SCENE_IMG = {1: (1, .45, .6, 1.0, 1.1), 2: (2, .5, .4, 1.0, 1.15), 3: (5, .4, .5), 4: (3, .3, .5), 5: (2, .5, .33, 1.5, 1.9),
             6: (6, .5, .6), 7: (4, .55, .5), 8: (1, .45, .6, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
