# SPAZIO (EHT/ESO CC BY 4.0: eso1907a M87*, eso2208-eht-mwa Sgr A*; NASA: Spitzer M87 PIA23122, Blue Marble as17-148-22727). Voce Piper.
# M87*: 10/4/2019, 55 milioni di anni luce, 6,5 miliardi di masse solari; 8 radiotelescopi = telescopio grande come la Terra;
# ~5 petabyte su dischi rigidi spediti in aereo; Sgr A* 2022.
LINES = [
    (1, "Questa è la prima foto di un buco nero mai scattata.", "Questa è | la prima FOTO | di un BUCO NERO | mai scattata.", 0),
    (2, "Si trova al centro della galassia emme ottantasette, a cinquantacinque milioni di anni luce.", "Si trova | al centro | della galassia M87, | a 55 MILIONI | di anni luce.", 0),
    (3, "Pesa come sei miliardi e mezzo di Soli.", "Pesa come | 6,5 MILIARDI | di SOLI.", 0),
    (4, "8 radiotelescopi sparsi nel mondo hanno lavorato come un unico telescopio grande quanto la Terra.", "Otto RADIOTELESCOPI | sparsi nel mondo | come un unico telescopio | grande quanto | la TERRA.", 0),
    (5, "Troppi dati per internet: hanno spedito i dischi rigidi in aereo.", "Troppi dati | per INTERNET: | hanno spedito | i dischi rigidi | in AEREO.", 0),
    (6, "Quel cerchio di luce è gas caldissimo che gli gira intorno. Il buco nero è l'ombra al centro.", "Quel cerchio di luce | è GAS CALDISSIMO | che gli gira intorno. | Il buco nero | è l'OMBRA al centro.", 0),
    (7, "Se ti piacciono questi segreti, iscriviti.", "Se ti piacciono | questi segreti, | ISCRIVITI.", 0),
    (8, "Guardala bene, perché...", "Guardala bene, | perché...", 0),
]
HEAD = {
    1: [("BUCO NERO", 170, "g"), ("la PRIMA foto", 110, "w")],
    2: [("55 MILIONI", 160, "w"), ("di anni luce", 110, "g")],
    3: [("6,5 MILIARDI", 150, "g"), ("di Soli", 120, "w")],
    4: [("COME LA TERRA", 140, "c"), ("8 radiotelescopi", 100, "w")],
    5: [("IN AEREO", 170, "c"), ("i dati sui dischi", 96, "w")],
    6: [("L'OMBRA", 170, "r"), ("è il buco nero", 110, "w")],
    7: [("ISCRIVITI", 160, "r"), ("un segreto al giorno", 84, "w")],
    8: [("BUCO NERO", 170, "g"), ("la PRIMA foto", 110, "w")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.15), 2: (2, .12, .5, 1.0, 1.2), 3: (1, .5, .5, 1.3, 1.1), 4: (3, .5, .5, 1.0, 1.15),
             5: (3, .5, .5, 1.2, 1.0), 6: (4, .5, .5, 1.0, 1.2), 7: (2, .12, .5, 1.2, 1.0), 8: (1, .5, .5, 1.1, 1.0)}
SONG = "output005.mp3"
TAIL = 0.25
