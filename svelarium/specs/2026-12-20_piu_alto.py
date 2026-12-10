# SPAZIO (foto NASA ISS, STS-64, Scott Kelly). Fino a ~5 cm (3%); Scott Kelly 340 giorni, più alto del gemello Mark, tornato normale in pochi giorni.
LINES = [
    (1, "Quanto diventeresti più alto, se andassi nello spazio?", "Quanto diventeresti | più ALTO, | se andassi | nello SPAZIO?", 0),
    (2, "Fino a cinque centimetri.", "Fino a | 5 CENTIMETRI.", 0),
    (3, "Sulla Terra la gravità ti schiaccia la schiena tutto il giorno.", "Sulla Terra | la GRAVITÀ | ti schiaccia la schiena | tutto il giorno.", 0),
    (4, "Lassù invece i dischi tra le vertebre si allungano, e la colonna si distende.", "Lassù invece | i dischi tra le VERTEBRE | si allungano, | e la colonna | si DISTENDE.", 0),
    (5, "L'astronauta Scott Kelly, dopo quasi un anno sulla Stazione spaziale, era più alto del suo gemello.", "L'astronauta | SCOTT KELLY, | dopo quasi un anno | sulla Stazione spaziale, | era più alto del suo GEMELLO.", 0),
    (6, "Ma dura poco: tornato sulla Terra, in pochi giorni era di nuovo alto come prima.", "Ma dura poco: | tornato sulla Terra, | in POCHI GIORNI | era di nuovo | alto come prima.", 0),
    (7, "E spesso, con la schiena allungata, arriva anche il mal di schiena.", "E spesso, | con la schiena allungata, | arriva anche | il MAL DI SCHIENA.", 0),
    (8, "Se ti piacciono questi segreti, iscriviti.", "Se ti piacciono | questi segreti, | ISCRIVITI.", 0),
    (9, "Quindi, se partissi domani...", "Quindi, | se partissi domani...", 0),
]
HEAD = {
    1: [("PIÙ ALTO", 170, "w"), ("nello spazio?", 110, "c")],
    2: [("+5 CM", 200, "g"), ("di altezza", 110, "w")],
    3: [("GRAVITÀ", 170, "w"), ("ti schiaccia", 110, "r")],
    4: [("SI ALLUNGA", 150, "c"), ("la colonna", 110, "w")],
    5: [("SCOTT KELLY", 140, "w"), ("più alto del gemello", 84, "g")],
    6: [("POCHI GIORNI", 130, "w"), ("e torna normale", 100, "g")],
    7: [("MAL DI", 170, "r"), ("SCHIENA", 150, "w")],
    8: [("ISCRIVITI", 160, "r"), ("un segreto al giorno", 84, "w")],
    9: [("PIÙ ALTO", 170, "w"), ("nello spazio?", 110, "c")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.15), 2: (2, .5, .5, 1.0, 1.15), 3: (6, .5, .5, 1.0, 1.15), 4: (2, .5, .4, 1.3, 1.1),
             5: (3, .5, .5, 1.0, 1.15), 6: (4, .5, .5, 1.0, 1.15), 7: (3, .55, .45, 1.3, 1.1), 8: (5, .5, .5, 1.0, 1.15),
             9: (1, .5, .5, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
