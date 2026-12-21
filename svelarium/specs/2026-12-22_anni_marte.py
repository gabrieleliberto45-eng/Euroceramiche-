# SPAZIO (foto NASA: Mars Viking PIA00407, Curiosity PIA24173, Mercury PIA12371, Juno PIA21775, Neptune Voyager 2 PIA01492). Voce Piper (it_IT-paola-medium).
# Anno marziano 687 giorni (20 anni -> 10,6), Mercurio 88 giorni (20 -> 83), Giove 11,86 anni (20 -> 1,7), Nettuno 164,8 anni.
LINES = [
    (1, "Quanti anni avresti, se fossi nato su Marte?", "Quanti ANNI | avresti, | se fossi nato | su MARTE?", 0),
    (2, "Hai venti anni? Su Marte ne avresti poco più di dieci.", "Hai 20 anni? | Su Marte | ne avresti | poco più di 10.", 0),
    (3, "Perché lì un anno dura seicentottantasette giorni: quasi il doppio.", "Perché lì | un anno dura | 687 GIORNI: | quasi il DOPPIO.", 0),
    (4, "Su Mercurio, invece, avresti già ottantatré anni.", "Su MERCURIO, | invece, | avresti già | 83 ANNI.", 0),
    (5, "Laggiù un anno dura solo ottantotto giorni.", "Laggiù | un anno dura | solo 88 GIORNI.", 0),
    (6, "Su Giove, non avresti ancora compiuto due anni.", "Su GIOVE, | non avresti | ancora compiuto | 2 ANNI.", 0),
    (7, "E su Nettuno? Non avresti mai festeggiato un compleanno: un suo anno dura quasi centosessantacinque dei nostri.", "E su NETTUNO? | Non avresti MAI | festeggiato | un compleanno: | un suo anno | dura 165 dei nostri.", 0),
    (8, "Se ti piacciono questi segreti, iscriviti.", "Se ti piacciono | questi segreti, | ISCRIVITI.", 0),
    (9, "Allora, tu quanti anni avresti?", "Allora, | tu quanti anni | avresti?", 0),
]
HEAD = {
    1: [("QUANTI ANNI", 160, "w"), ("avresti su MARTE?", 100, "g")],
    2: [("DA 20 A 10", 170, "g"), ("anni su Marte", 110, "w")],
    3: [("687 GIORNI", 160, "w"), ("un anno marziano", 96, "g")],
    4: [("83 ANNI", 190, "c"), ("su Mercurio", 110, "w")],
    5: [("88 GIORNI", 170, "c"), ("un anno su Mercurio", 90, "w")],
    6: [("NEANCHE 2", 160, "g"), ("anni su Giove", 110, "w")],
    7: [("0 COMPLEANNI", 140, "c"), ("su Nettuno", 110, "w")],
    8: [("ISCRIVITI", 160, "r"), ("un segreto al giorno", 84, "w")],
    9: [("QUANTI ANNI", 160, "w"), ("avresti su MARTE?", 100, "g")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.15), 2: (2, .55, .5, 1.0, 1.15), 3: (1, .5, .5, 1.25, 1.05), 4: (3, .5, .5, 1.0, 1.15),
             5: (3, .5, .5, 1.2, 1.0), 6: (4, .5, .5, 1.0, 1.2), 7: (5, .5, .5, 1.0, 1.15), 8: (2, .5, .5, 1.15, 1.0),
             9: (1, .5, .5, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
