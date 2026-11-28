# STORIA (preistoria, Toscana). Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "Le otturazioni più antiche del mondo sono state trovate in Italia.", "Le otturazioni | più antiche del mondo | sono state trovate | in ITALIA.", 0),
    (1, "E hanno tredicimila anni.", "E hanno | 13.000 ANNI.", 0),
    (2, "Siamo in Toscana, vicino a Lucca, in un riparo di roccia chiamato Riparo Fredian.", "Siamo in Toscana, | vicino a Lucca, | in un riparo di roccia | chiamato Riparo Fredian.", 0),
    (3, "Qui gli archeologi hanno trovato due denti umani dell'età della pietra.", "Qui gli archeologi | hanno trovato | due DENTI umani | dell'età della pietra.", 0),
    (4, "Dentro, due buchi grandi, scavati apposta.", "Dentro, | due buchi grandi, | scavati APPOSTA.", 0),
    (5, "Al microscopio si vedono i segni di attrezzi di pietra, usati per raschiare via la carie.", "Al microscopio | si vedono i segni | di attrezzi di pietra, | usati per raschiare via | la CARIE.", 0),
    (6, "Poi i buchi venivano riempiti con bitume, mescolato a fibre vegetali e peli.", "Poi i buchi | venivano riempiti | con BITUME, | mescolato a fibre vegetali | e peli.", 0),
    (7, "Un'otturazione, tredicimila anni prima dell'anestesia.", "Un'otturazione, | 13.000 anni prima | dell'ANESTESIA.", 0),
    (8, "Lo studio è stato pubblicato nel duemiladiciassette dall'Università di Bologna.", "Lo studio | è stato pubblicato nel 2017 | dall'Università di Bologna.", 0),
    (9, "E quel paziente, probabilmente, urlava parecchio...", "E quel paziente, | probabilmente, | urlava parecchio...", 0),
]
HEAD = {
    1: [("LA PRIMA OTTURAZIONE", 100, "w"), ("13.000 anni fa", 96, "g")],
    2: [("TOSCANA", 170, "w"), ("vicino a Lucca", 90, "g")],
    3: [("2 DENTI", 180, "w"), ("dell'età della pietra", 76, "g")],
    4: [("SCAVATI", 170, "r"), ("apposta", 100, "w")],
    5: [("ATTREZZI", 160, "w"), ("di pietra", 100, "g")],
    6: [("BITUME", 180, "g"), ("al posto del cemento", 74, "w")],
    7: [("SENZA", 180, "r"), ("anestesia", 110, "w")],
    8: [("2017", 200, "g"), ("Università di Bologna", 78, "w")],
    9: [("LA PRIMA OTTURAZIONE", 100, "w"), ("13.000 anni fa", 96, "g")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (5, .5, .5),
             6: (6, .5, .5), 7: (1, .5, .45, 1.35, 1.2), 8: (7, .5, .5), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output008.mp3"
TAIL = 0.25
