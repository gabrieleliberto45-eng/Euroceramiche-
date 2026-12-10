# SPAZIO (foto NASA SDO, ISS, STS-77, Blue Marble). Luce Sole-Terra ~8 min 20 s; la gravità viaggia alla velocità della luce.
LINES = [
    (1, "Se il Sole sparisse adesso, quando te ne accorgeresti?", "Se il SOLE | sparisse adesso, | quando te ne | ACCORGERESTI?", 0),
    (2, "Non subito. Te ne accorgeresti solo dopo otto minuti.", "Non subito. | Te ne accorgeresti | solo dopo | 8 MINUTI.", 0),
    (3, "È il tempo che la luce impiega per arrivare dal Sole fino a te: centocinquanta milioni di chilometri.", "È il tempo che | la LUCE impiega | per arrivare dal Sole | fino a te: | 150 MILIONI di km.", 0),
    (4, "Continueresti a vederlo brillare per otto minuti, anche se non c'è più.", "Continueresti a | vederlo BRILLARE | per 8 minuti, | anche se | NON C'È PIÙ.", 0),
    (5, "E anche la Terra continuerebbe a girargli intorno, perché la gravità viaggia alla velocità della luce.", "E anche la Terra | continuerebbe a | girargli intorno, | perché la GRAVITÀ | viaggia alla | velocità della luce.", 0),
    (6, "Poi, il buio. E la Terra partirebbe dritta nello spazio.", "Poi, | il BUIO. | E la Terra partirebbe | DRITTA | nello spazio.", 0),
    (7, "Di notte vedresti ancora le stelle: la loro luce è partita anni fa.", "Di notte | vedresti ancora | le STELLE: | la loro luce | è partita ANNI FA.", 0),
    (8, "Se ti piacciono questi segreti, iscriviti.", "Se ti piacciono | questi segreti, | ISCRIVITI.", 0),
    (9, "Quindi, ora che lo sai...", "Quindi, | ora che lo sai...", 0),
]
HEAD = {
    1: [("SE IL SOLE", 160, "g"), ("SPARISSE?", 140, "w")],
    2: [("8 MINUTI", 180, "g"), ("dopo", 110, "w")],
    3: [("150 MILIONI", 130, "w"), ("di km di luce", 100, "g")],
    4: [("LO VEDRESTI", 130, "w"), ("ancora brillare", 100, "g")],
    5: [("GRAVITÀ", 170, "c"), ("alla velocità della luce", 74, "w")],
    6: [("IL BUIO", 180, "r"), ("e la Terra se ne va", 86, "w")],
    7: [("LE STELLE", 160, "w"), ("luce di anni fa", 100, "c")],
    8: [("ISCRIVITI", 160, "r"), ("un segreto al giorno", 84, "w")],
    9: [("SE IL SOLE", 160, "g"), ("SPARISSE?", 140, "w")],
}
SCENE_IMG = {1: (2, .5, .5, 1.0, 1.15), 2: (4, .5, .5, 1.0, 1.2), 3: (2, .3, .5, 1.3, 1.1), 4: (3, .5, .5, 1.0, 1.15),
             5: (5, .5, .5, 1.0, 1.15), 6: (6, .5, .5, 1.0, 1.2), 7: (6, .55, .3, 1.3, 1.1), 8: (5, .5, .5, 1.2, 1.0),
             9: (2, .5, .5, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
