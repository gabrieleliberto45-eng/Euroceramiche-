# CURIOSITÀ (oggetti). Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "Hai mai usato il taschino piccolo dei jeans?", "Hai mai usato | il TASCHINO piccolo | dei jeans?", 0),
    (2, "Quasi nessuno sa a cosa serve.", "Quasi nessuno sa | a cosa serve.", 0),
    (3, "Serviva a tenere l'orologio da tasca.", "Serviva a tenere | l'OROLOGIO DA TASCA.", 0),
    (4, "Nel milleottocentosettantatré, Levi Strauss e il sarto Jacob Davis brevettano i jeans con i rivetti di rame.", "Nel 1873, | Levi Strauss | e il sarto Jacob Davis | brevettano i jeans | con i rivetti di RAME.", 0),
    (5, "Erano pantaloni da lavoro, per minatori e operai.", "Erano pantaloni da lavoro, | per MINATORI | e operai.", 0),
    (6, "E all'epoca l'orologio non si portava al polso, ma in tasca, attaccato a una catenella.", "E all'epoca | l'orologio non si portava | al polso, | ma IN TASCA, | attaccato a una catenella.", 0),
    (7, "Così nacque quel taschino: per proteggerlo.", "Così nacque quel taschino: | per PROTEGGERLO.", 0),
    (8, "Gli orologi da polso sono arrivati, ma il taschino è rimasto, da più di centocinquant'anni.", "Gli orologi da polso | sono arrivati, | ma il taschino è rimasto, | da più di 150 ANNI.", 0),
    (9, "E adesso, ogni volta che lo vedi, ci penserai...", "E adesso, | ogni volta che lo vedi, | ci penserai...", 0),
]
HEAD = {
    1: [("A COSA SERVE?", 124, "w"), ("il taschino dei jeans", 76, "g")],
    2: [("NESSUNO", 170, "r"), ("lo sa", 110, "w")],
    3: [("L'OROLOGIO", 150, "g"), ("da tasca", 100, "w")],
    4: [("1873", 200, "g"), ("i primi jeans", 90, "w")],
    5: [("DA LAVORO", 150, "w"), ("minatori e operai", 84, "g")],
    6: [("IN TASCA", 170, "w"), ("non al polso", 96, "c")],
    7: [("PROTEGGERLO", 140, "g")],
    8: [("150 ANNI", 180, "g"), ("ed è ancora lì", 90, "w")],
    9: [("A COSA SERVE?", 124, "w"), ("il taschino dei jeans", 76, "g")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (5, .5, .5),
             6: (6, .5, .5), 7: (3, .5, .5, 1.35, 1.2), 8: (7, .5, .5), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output008.mp3"
TAIL = 0.25
