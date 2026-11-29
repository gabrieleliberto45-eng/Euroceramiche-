# SCIENZA (natura). Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "Gli squali esistono da prima degli alberi.", "Gli SQUALI | esistono da prima | degli ALBERI.", 0),
    (2, "I primi alberi sono comparsi circa trecentottantacinque milioni di anni fa.", "I primi alberi | sono comparsi circa | 385 MILIONI di anni fa.", 0),
    (3, "Ma le prime scaglie di squalo sono ancora più antiche: circa quattrocentocinquanta milioni di anni.", "Ma le prime scaglie di squalo | sono ancora più antiche: | circa 450 MILIONI di anni.", 0),
    (4, "Hanno visto nascere i dinosauri.", "Hanno visto nascere | i DINOSAURI.", 0),
    (5, "E li hanno visti sparire.", "E li hanno visti | SPARIRE.", 0),
    (6, "Sono sopravvissuti a cinque estinzioni di massa.", "Sono sopravvissuti | a 5 ESTINZIONI | di massa.", 0),
    (7, "Il segreto? Uno scheletro leggero di cartilagine, e denti che si rinnovano per tutta la vita.", "Il segreto? | Uno scheletro leggero | di CARTILAGINE, | e denti che si rinnovano | per tutta la vita.", 0),
    (8, "Uno squalo può perdere migliaia di denti nella sua vita.", "Uno squalo | può perdere | MIGLIAIA DI DENTI | nella sua vita.", 0),
    (9, "Ed erano già qui, quando sulla Terra non c'era nemmeno un albero...", "Ed erano già qui, | quando sulla Terra | non c'era nemmeno | un albero...", 0),
]
HEAD = {
    1: [("PRIMA DEGLI", 140, "w"), ("ALBERI", 170, "g")],
    2: [("385 MILIONI", 140, "g"), ("di anni: i primi alberi", 70, "w")],
    3: [("450 MILIONI", 140, "c"), ("di anni: gli squali", 76, "w")],
    4: [("I DINOSAURI", 140, "w"), ("li hanno visti nascere", 70, "g")],
    5: [("E SPARIRE", 160, "r")],
    6: [("5 ESTINZIONI", 136, "r"), ("sopravvissuti", 96, "w")],
    7: [("IL SEGRETO", 150, "w"), ("cartilagine e denti", 80, "g")],
    8: [("MIGLIAIA", 160, "w"), ("di denti in una vita", 76, "g")],
    9: [("PRIMA DEGLI", 140, "w"), ("ALBERI", 170, "g")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (5, .5, .5),
             6: (6, .5, .5), 7: (7, .5, .5), 8: (8, .5, .5), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
