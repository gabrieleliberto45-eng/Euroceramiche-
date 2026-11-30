# CURIOSITÀ (corpo umano). Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "Il tuo cuore batte circa centomila volte al giorno.", "Il tuo cuore batte | circa 100.000 VOLTE | al giorno.", 0),
    (2, "Senza fermarsi mai, nemmeno quando dormi.", "Senza fermarsi MAI, | nemmeno quando dormi.", 0),
    (3, "In una vita fanno più di due miliardi e mezzo di battiti.", "In una vita | fanno più di | 2,5 MILIARDI | di battiti.", 0),
    (4, "Ogni minuto pompa circa cinque litri di sangue.", "Ogni minuto | pompa circa | 5 LITRI di sangue.", 0),
    (5, "In un giorno, più di settemila litri.", "In un giorno, | più di 7.000 LITRI.", 0),
    (6, "In tutta la vita, abbastanza da riempire decine di piscine olimpioniche.", "In tutta la vita, | abbastanza da riempire | DECINE DI PISCINE | olimpioniche.", 0),
    (7, "Ed è grande più o meno quanto il tuo pugno.", "Ed è grande | più o meno | quanto il tuo PUGNO.", 0),
    (8, "Il primo battito arriva prima ancora di nascere: dopo circa sei settimane di gravidanza.", "Il primo battito | arriva prima ancora di nascere: | dopo circa | 6 SETTIMANE di gravidanza.", 0),
    (9, "E da quel momento, non si ferma più...", "E da quel momento, | non si ferma | più...", 0),
]
HEAD = {
    1: [("100.000", 190, "r"), ("battiti al giorno", 90, "w")],
    2: [("MAI FERMO", 160, "w"), ("nemmeno nel sonno", 80, "c")],
    3: [("2,5 MILIARDI", 140, "r"), ("in una vita", 96, "w")],
    4: [("5 LITRI", 180, "r"), ("al minuto", 100, "w")],
    5: [("7.000 LITRI", 150, "w"), ("al giorno", 100, "r")],
    6: [("DECINE", 170, "c"), ("di piscine olimpioniche", 70, "w")],
    7: [("COME UN PUGNO", 124, "w"), ("le sue dimensioni", 80, "g")],
    8: [("6 SETTIMANE", 140, "g"), ("il primo battito", 86, "w")],
    9: [("100.000", 190, "r"), ("battiti al giorno", 90, "w")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (5, .5, .5),
             6: (6, .5, .5), 7: (7, .5, .5), 8: (8, .5, .5), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output008.mp3"
TAIL = 0.25
