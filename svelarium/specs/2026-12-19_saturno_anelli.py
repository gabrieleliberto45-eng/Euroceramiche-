# SPAZIO (foto NASA/JPL Cassini, illustrazione NASA ring rain). "Ring rain": piscina olimpionica ogni 30 min; anelli spariti in <300 milioni di anni (NASA 2018).
LINES = [
    (1, "Lo sapevi che Saturno sta perdendo i suoi anelli?", "Lo sapevi che | SATURNO | sta perdendo | i suoi ANELLI?", 0),
    (2, "Sono fatti di miliardi di pezzi di ghiaccio: alcuni piccoli come granelli, altri grandi come case.", "Sono fatti di | miliardi di pezzi | di GHIACCIO: | alcuni come granelli, | altri come CASE.", 0),
    (3, "Larghi quasi trecentomila chilometri, in molti punti sono spessi appena dieci metri.", "Larghi quasi | 300.000 KM, | in molti punti | sono spessi appena | 10 METRI.", 0),
    (4, "Eppure stanno piovendo su Saturno, attirati dalla sua gravità.", "Eppure | stanno PIOVENDO | su Saturno, | attirati dalla | sua gravità.", 0),
    (5, "Ogni mezz'ora ne cade abbastanza da riempire una piscina olimpionica.", "Ogni MEZZ'ORA | ne cade abbastanza | da riempire una | PISCINA olimpionica.", 0),
    (6, "Tra trecento milioni di anni, potrebbero essere spariti.", "Tra 300 MILIONI | di anni, | potrebbero essere | SPARITI.", 0),
    (7, "Ma sei fortunato: tu li puoi ancora vedere, anche con un piccolo telescopio.", "Ma sei FORTUNATO: | tu li puoi | ancora vedere, | anche con un | piccolo telescopio.", 0),
    (8, "Se ti piacciono questi segreti, iscriviti.", "Se ti piacciono | questi segreti, | ISCRIVITI.", 0),
    (9, "Quindi, la prossima volta che lo guardi...", "Quindi, | la prossima volta | che lo guardi...", 0),
]
HEAD = {
    1: [("SATURNO", 170, "g"), ("perde gli ANELLI", 100, "w")],
    2: [("GHIACCIO", 170, "c"), ("pezzi grandi come case", 80, "w")],
    3: [("10 METRI", 170, "w"), ("di spessore", 110, "g")],
    4: [("PIOVONO", 170, "c"), ("su Saturno", 110, "w")],
    5: [("1 PISCINA", 160, "c"), ("ogni mezz'ora", 100, "w")],
    6: [("SPARITI", 170, "r"), ("tra 300 milioni di anni", 80, "w")],
    7: [("TU LI VEDI", 150, "g"), ("ancora", 110, "w")],
    8: [("ISCRIVITI", 160, "r"), ("un segreto al giorno", 84, "w")],
    9: [("SATURNO", 170, "g"), ("perde gli ANELLI", 100, "w")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.15), 2: (5, .5, .5, 1.0, 1.2), 3: (3, .5, .5, 1.0, 1.2), 4: (4, .45, .5, 1.0, 1.2),
             5: (6, .5, .5, 1.0, 1.2), 6: (4, .6, .5, 1.3, 1.1), 7: (1, .5, .5, 1.3, 1.1), 8: (5, .5, .5, 1.2, 1.0),
             9: (1, .5, .5, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
