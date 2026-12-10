# SPAZIO (foto NASA vere: Hubble Alpha Centauri, STS-75, lancio Voyager 1, JPL, NASA/Bill Ingalls). Pubblico dominio NASA.
# Fatti: Proxima 4,24 anni luce ~ 40.000 miliardi km; Voyager 1 ~17 km/s -> ~75.000 anni; lanciata 5/9/1977;
# un giorno luce da noi a novembre 2026 (NASA, Empire State dorato il 17/11/2026); Proxima b in zona abitabile.
LINES = [
    (1, "Quanto ci metteresti ad arrivare alla stella più vicina?", "Quanto ci metteresti | ad arrivare alla | STELLA | più vicina?", 0),
    (2, "Non il Sole: l'altra. Si chiama Proxima Centauri.", "Non il Sole: | l'altra. | Si chiama | PROXIMA CENTAURI.", 0),
    (3, "Dista quarantamila miliardi di chilometri: la sua luce impiega più di quattro anni per arrivare.", "Dista | 40.000 MILIARDI di km: | la sua luce impiega | più di 4 ANNI | per arrivare.", 0),
    (4, "Voyager uno è la sonda più lontana che abbiamo mai lanciato.", "VOYAGER 1 | è la sonda | più LONTANA | che abbiamo mai lanciato.", 0),
    (5, "Viaggia da quarantanove anni, e a novembre è diventata il primo oggetto umano a un giorno luce da noi.", "Viaggia da | 49 ANNI, | e a novembre è diventata | il primo oggetto umano | a UN GIORNO LUCE | da noi.", 0),
    (6, "Eppure, alla sua velocità, per arrivare a Proxima servirebbero settantacinquemila anni.", "Eppure, | alla sua velocità, | per arrivare a Proxima | servirebbero | 75.000 ANNI.", 0),
    (7, "Porta con sé un disco d'oro, con suoni e immagini della Terra.", "Porta con sé | un DISCO D'ORO, | con suoni e immagini | della TERRA.", 0),
    (8, "Intorno a Proxima, poi, gira un pianeta dove potrebbe esserci acqua liquida.", "Intorno a Proxima, | poi, gira un PIANETA | dove potrebbe esserci | ACQUA liquida.", 0),
    (9, "Se ti piacciono questi segreti, iscriviti.", "Se ti piacciono | questi segreti, | ISCRIVITI.", 0),
    (10, "Quindi, se partissi oggi...", "Quindi, | se partissi oggi...", 0),
]
HEAD = {
    1: [("LA STELLA", 160, "w"), ("più vicina?", 110, "g")],
    2: [("PROXIMA", 170, "c"), ("CENTAURI", 130, "w")],
    3: [("4,2 ANNI", 160, "g"), ("alla luce", 110, "w")],
    4: [("VOYAGER 1", 160, "w"), ("la più lontana", 100, "c")],
    5: [("1 GIORNO LUCE", 110, "g"), ("dopo 49 anni", 100, "w")],
    6: [("75.000 ANNI", 140, "r"), ("per arrivarci", 100, "w")],
    7: [("DISCO D'ORO", 140, "g"), ("suoni della Terra", 90, "w")],
    8: [("UN PIANETA", 140, "c"), ("con acqua?", 110, "w")],
    9: [("ISCRIVITI", 160, "r"), ("un segreto al giorno", 84, "w")],
    10: [("LA STELLA", 160, "w"), ("più vicina?", 110, "g")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.15), 2: (1, .65, .5, 1.3, 1.1), 3: (2, .7, .45, 1.0, 1.2), 4: (3, .5, .45, 1.0, 1.15),
             5: (5, .5, .5, 1.0, 1.15), 6: (4, .75, .4, 1.4, 1.2), 7: (7, .4, .5, 1.0, 1.2), 8: (1, .35, .5, 1.2, 1.4),
             9: (6, .5, .5, 1.0, 1.15), 10: (1, .5, .5, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
