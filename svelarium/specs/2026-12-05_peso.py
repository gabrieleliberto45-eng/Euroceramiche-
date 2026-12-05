# SPAZIO (foto NASA vere). Stile nuovo: titolo a domanda + "tu". Immagini: NASA, NASA/JPL-Caltech/SwRI/MSSS, NASA/JHUAPL/SwRI, NASA/SDO.
LINES = [
    (1, "Se pesi settanta chili, sai quanto peseresti su Giove?", "Se pesi 70 CHILI, | sai quanto peseresti | su GIOVE?", 0),
    (2, "Partiamo dalla Luna: lì la bilancia segnerebbe meno di dodici chili.", "Partiamo dalla LUNA: | lì la bilancia segnerebbe | meno di 12 CHILI.", 0),
    (3, "Per questo gli astronauti dell'Apollo saltavano come canguri.", "Per questo | gli astronauti dell'Apollo | saltavano come CANGURI.", 0),
    (4, "Su Marte saresti sui ventisette chili.", "Su MARTE | saresti sui | 27 CHILI.", 0),
    (5, "Su Plutone, poco più di quattro: un salto e voleresti per otto metri.", "Su PLUTONE, | poco più di 4: | un salto | e voleresti per 8 METRI.", 0),
    (6, "Ma su Giove la bilancia segnerebbe quasi centottanta chili.", "Ma su GIOVE | la bilancia segnerebbe | quasi 180 CHILI.", 0),
    (7, "E sul Sole? Quasi due tonnellate: non riusciresti nemmeno ad alzarti.", "E sul SOLE? | Quasi 2 TONNELLATE: | non riusciresti | nemmeno ad alzarti.", 0),
    (8, "Eppure tu saresti sempre lo stesso: cambia solo la forza con cui il pianeta ti tira giù.", "Eppure TU | saresti sempre lo stesso: | cambia solo la forza | con cui il pianeta | ti tira giù.", 0),
    (9, "Allora...", "Allora...", 0),
]
HEAD = {
    1: [("QUANTO PESI", 130, "w"), ("su GIOVE?", 130, "r")],
    2: [("LUNA", 200, "w"), ("meno di 12 kg", 100, "g")],
    3: [("CANGURI", 170, "g"), ("sulla Luna", 100, "w")],
    4: [("MARTE", 190, "r"), ("27 kg", 120, "w")],
    5: [("PLUTONE", 170, "w"), ("4 kg e salti 8 m", 86, "c")],
    6: [("GIOVE", 200, "r"), ("quasi 180 kg", 110, "w")],
    7: [("SOLE", 200, "g"), ("quasi 2 TONNELLATE", 84, "r")],
    8: [("SEI SEMPRE TU", 120, "w"), ("cambia la gravità", 86, "c")],
    9: [("QUANTO PESI", 130, "w"), ("su GIOVE?", 130, "r")],
}
SCENE_IMG = {1: (1, .55, .5, 1.0, 1.1), 2: (2, .5, .5, 1.0, 1.1), 3: (3, .63, .5), 4: (4, .55, .5), 5: (5, .5, .5),
             6: (6, .35, .45, 1.1, 1.3), 7: (7, .5, .5, 1.0, 1.15), 8: (4, .4, .7, 1.2, 1.0), 9: (1, .55, .5, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
