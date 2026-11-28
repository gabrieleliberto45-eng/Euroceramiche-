# CURIOSITÀ (Italia). Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "La Torre di Pisa è stata raddrizzata.", "La Torre di Pisa | è stata RADDRIZZATA.", 0),
    (2, "Pende da più di ottocento anni: cominciò a inclinarsi mentre la stavano ancora costruendo.", "Pende da più di | 800 ANNI: | cominciò a inclinarsi | mentre la stavano | ancora costruendo.", 0),
    (3, "Il terreno sotto, morbido e pieno d'acqua, cedeva da un lato.", "Il terreno sotto, | morbido e pieno d'acqua, | CEDEVA da un lato.", 0),
    (4, "Nel millenovecentonovanta la torre fu chiusa al pubblico: rischiava di crollare.", "Nel 1990 | la torre fu chiusa | al pubblico: | rischiava di CROLLARE.", 0),
    (5, "Gli ingegneri tolsero un po' di terra dal lato opposto, poco alla volta.", "Gli ingegneri | tolsero un po' di terra | dal lato opposto, | poco alla volta.", 0),
    (6, "E la torre, lentamente, si raddrizzò di circa quaranta centimetri.", "E la torre, | lentamente, | si raddrizzò | di circa 40 CENTIMETRI.", 0),
    (7, "Nel duemilauno riaprì ai visitatori.", "Nel 2001 | riaprì ai visitatori.", 0),
    (8, "Oggi pende ancora, ma è stabile per almeno duecento anni.", "Oggi pende ancora, | ma è STABILE | per almeno 200 anni.", 0),
    (9, "Ma attenzione: non l'hanno raddrizzata del tutto...", "Ma attenzione: | non l'hanno raddrizzata | del tutto...", 0),
]
HEAD = {
    1: [("RADDRIZZATA", 140, "w"), ("la Torre di Pisa", 90, "g")],
    2: [("800 ANNI", 170, "g"), ("che pende", 96, "w")],
    3: [("IL TERRENO", 150, "w"), ("morbido e bagnato", 80, "c")],
    4: [("1990", 200, "r"), ("chiusa: rischiava di crollare", 58, "w")],
    5: [("TOGLIERE TERRA", 116, "w"), ("dal lato opposto", 84, "g")],
    6: [("40 CM", 200, "g"), ("più dritta", 100, "w")],
    7: [("2001", 200, "g"), ("riapre", 110, "w")],
    8: [("STABILE", 180, "w"), ("per almeno 200 anni", 76, "g")],
    9: [("RADDRIZZATA", 140, "w"), ("la Torre di Pisa", 90, "g")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (5, .5, .5),
             6: (1, .5, .4, 1.3, 1.15), 7: (6, .5, .5), 8: (1, .5, .45, 1.15, 1.25), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output005.mp3"
TAIL = 0.25
