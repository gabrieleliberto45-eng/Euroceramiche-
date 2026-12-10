# SPAZIO (foto/dati radar NASA Magellan, SDO). Venere: rotazione 243 g, anno 225 g, retrograda, ~464 °C, 92 bar, acido solforico.
LINES = [
    (1, "Su quale pianeta un giorno dura più di un anno?", "Su quale pianeta | un GIORNO | dura più | di un ANNO?", 0),
    (2, "Venere. Gira su se stesso così lentamente che un giorno dura duecentoquarantatré giorni terrestri.", "VENERE. | Gira su se stesso | così lentamente che | un giorno dura | 243 GIORNI terrestri.", 0),
    (3, "Ma fa il giro del Sole in duecentoventicinque.", "Ma fa il giro | del Sole | in 225.", 0),
    (4, "E gira al contrario: lì il Sole sorge a ovest.", "E gira al CONTRARIO: | lì il Sole | sorge a OVEST.", 0),
    (5, "Sulla superficie ci sono quattrocentosessanta gradi, più di un forno a legna.", "Sulla superficie | ci sono 460 GRADI, | più di un | forno a legna.", 0),
    (6, "Il piombo, lì, si scioglierebbe.", "Il PIOMBO, lì, | si scioglierebbe.", 0),
    (7, "E la pressione è novanta volte quella della Terra: come stare a novecento metri sott'acqua.", "E la pressione è | 90 VOLTE | quella della Terra: | come stare a | 900 METRI sott'acqua.", 0),
    (8, "Le nuvole sono fatte di acido solforico.", "Le nuvole | sono fatte di | ACIDO SOLFORICO.", 0),
    (9, "Se ti piacciono questi segreti, iscriviti.", "Se ti piacciono | questi segreti, | ISCRIVITI.", 0),
    (10, "Allora, secondo te...", "Allora, | secondo te...", 0),
]
HEAD = {
    1: [("1 GIORNO", 170, "w"), ("più lungo di 1 ANNO?", 86, "g")],
    2: [("VENERE", 180, "g"), ("giorno: 243 giorni", 90, "w")],
    3: [("ANNO: 225", 160, "w"), ("giorni", 110, "g")],
    4: [("IL SOLE", 160, "g"), ("sorge a OVEST", 110, "w")],
    5: [("460 °C", 190, "r"), ("più di un forno", 100, "w")],
    6: [("PIOMBO", 170, "w"), ("sciolto", 110, "r")],
    7: [("90 VOLTE", 160, "c"), ("la pressione", 100, "w")],
    8: [("ACIDO", 180, "g"), ("solforico", 110, "w")],
    9: [("ISCRIVITI", 160, "r"), ("un segreto al giorno", 84, "w")],
    10: [("1 GIORNO", 170, "w"), ("più lungo di 1 ANNO?", 86, "g")],
}
SCENE_IMG = {1: (2, .5, .5, 1.0, 1.15), 2: (1, .5, .5, 1.0, 1.15), 3: (6, .5, .5, 1.0, 1.15), 4: (7, .5, .5, 1.0, 1.15),
             5: (5, .5, .5, 1.0, 1.2), 6: (4, .4, .5, 1.0, 1.2), 7: (5, .7, .5, 1.3, 1.1), 8: (3, .5, .5, 1.2, 1.0),
             9: (2, .5, .5, 1.3, 1.1), 10: (2, .5, .5, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
