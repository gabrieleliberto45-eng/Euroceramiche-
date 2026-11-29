# SCIENZA/SPAZIO. Immagini: NASA/JPL, NASA/JHUAPL/SwRI, NASA/JPL-Caltech/SwRI/MSSS (pubblico dominio).
LINES = [
    (1, "C'è un posto con più di quattrocento vulcani attivi.", "C'è un posto | con più di | 400 VULCANI attivi.", 0),
    (2, "Non è sulla Terra: è Io, una luna di Giove.", "Non è sulla Terra: | è IO, | una luna di Giove.", 0),
    (3, "È appena più grande della nostra Luna, ma è il corpo più vulcanico del Sistema Solare.", "È appena più grande | della nostra Luna, | ma è il corpo | più VULCANICO | del Sistema Solare.", 0),
    (4, "Alcune eruzioni lanciano zolfo nello spazio, a centinaia di chilometri di altezza.", "Alcune eruzioni | lanciano zolfo nello spazio, | a CENTINAIA DI KM | di altezza.", 0),
    (5, "Il motivo? Giove.", "Il motivo? | GIOVE.", 0),
    (6, "La sua gravità enorme schiaccia e stira Io di continuo, come una pallina antistress.", "La sua gravità enorme | schiaccia e stira Io | di continuo, | come una pallina ANTISTRESS.", 0),
    (7, "Questo attrito scalda l'interno della luna e fonde la roccia.", "Questo attrito | scalda l'interno della luna | e FONDE LA ROCCIA.", 0),
    (8, "Per questo la superficie di Io cambia colore e forma in pochi anni.", "Per questo | la superficie di Io | cambia colore e forma | in POCHI ANNI.", 0),
    (9, "E i vulcani non si fermano mai...", "E i vulcani | non si fermano | mai...", 0),
]
HEAD = {
    1: [("400 VULCANI", 140, "r"), ("attivi", 110, "w")],
    2: [("IO", 220, "g"), ("una luna di Giove", 84, "w")],
    3: [("IL PIÙ VULCANICO", 110, "w"), ("del Sistema Solare", 80, "g")],
    4: [("CENTINAIA DI KM", 112, "r"), ("di altezza", 96, "w")],
    5: [("GIOVE", 190, "g")],
    6: [("SCHIACCIATA", 140, "w"), ("come un antistress", 80, "c")],
    7: [("ROCCIA FUSA", 140, "r"), ("dall'attrito", 90, "w")],
    8: [("CAMBIA", 180, "w"), ("in pochi anni", 96, "g")],
    9: [("400 VULCANI", 140, "r"), ("attivi", 110, "w")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .26, .45, 1.2, 1.4), 3: (3, .5, .5), 4: (4, .3, .3), 5: (5, .85, .3, 1.3, 1.5),
             6: (2, .1, .5, 1.0, 1.15), 7: (6, .4, .3), 8: (7, .5, .5), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
