# SPAZIO. Immagini: NASA/JPL-Caltech/MSSS, NASA (pubblico dominio).
LINES = [
    (1, "Su Marte, il tramonto è blu.", "Su Marte, | il tramonto è BLU.", 0),
    (2, "Questa foto l'ha scattata il rover Curiosity, nel duemilaquindici.", "Questa foto | l'ha scattata | il rover CURIOSITY, | nel 2015.", 0),
    (3, "Di giorno, il cielo di Marte è rosato, color caramello.", "Di giorno, | il cielo di Marte | è ROSATO, | color caramello.", 0),
    (4, "Ma quando il Sole tramonta, intorno a lui si accende un alone azzurro.", "Ma quando il Sole tramonta, | intorno a lui si accende | un alone AZZURRO.", 0),
    (5, "Il motivo è la polvere.", "Il motivo è | la POLVERE.", 0),
    (6, "Le particelle finissime nell'aria marziana lasciano passare meglio la luce blu, vicino al Sole.", "Le particelle finissime | nell'aria marziana | lasciano passare meglio | la luce BLU, | vicino al Sole.", 0),
    (7, "Sulla Terra succede il contrario: il cielo è blu di giorno, e il tramonto è rosso.", "Sulla Terra | succede il CONTRARIO: | il cielo è blu di giorno, | e il tramonto è rosso.", 0),
    (8, "E Marte, dal Sole, riceve meno della metà della luce che arriva a noi.", "E Marte, dal Sole, | riceve MENO DELLA METÀ | della luce | che arriva a noi.", 0),
    (9, "Per questo, lassù, il giorno finisce in blu...", "Per questo, | lassù, | il giorno finisce in blu...", 0),
]
HEAD = {
    1: [("TRAMONTO BLU", 124, "c"), ("su Marte", 100, "w")],
    2: [("CURIOSITY", 160, "w"), ("2015", 120, "g")],
    3: [("DI GIORNO", 150, "w"), ("cielo rosato", 96, "g")],
    4: [("AL TRAMONTO", 130, "w"), ("un alone azzurro", 86, "c")],
    5: [("LA POLVERE", 150, "g")],
    6: [("LUCE BLU", 170, "c"), ("vicino al Sole", 90, "w")],
    7: [("SULLA TERRA", 140, "w"), ("è il contrario", 90, "g")],
    8: [("MENO DELLA METÀ", 112, "w"), ("della luce del Sole", 80, "g")],
    9: [("TRAMONTO BLU", 124, "c"), ("su Marte", 100, "w")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .45, .5), 3: (3, .5, .5), 4: (1, .34, .74, 1.5, 1.8), 5: (5, .5, .5),
             6: (4, .5, .5), 7: (6, .3, .5), 8: (7, .5, .5), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
