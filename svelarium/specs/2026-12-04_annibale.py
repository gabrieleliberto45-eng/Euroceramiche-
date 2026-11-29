# STORIA (antichità). Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "Questo generale portò trentasette elefanti attraverso le Alpi.", "Questo generale | portò 37 ELEFANTI | attraverso le ALPI.", 0),
    (2, "Era Annibale, il nemico più temuto di Roma.", "Era ANNIBALE, | il nemico più temuto | di Roma.", 0),
    (3, "Nel duecentodiciotto avanti Cristo partì dalla Spagna per attaccare l'Italia da nord.", "Nel 218 a.C. | partì dalla Spagna | per attaccare l'Italia | da NORD.", 0),
    (4, "Superò i Pirenei, attraversò il Rodano con zattere enormi, e arrivò alle montagne.", "Superò i Pirenei, | attraversò il Rodano | con ZATTERE enormi, | e arrivò alle montagne.", 0),
    (5, "Sulle Alpi trovò neve, frane e tribù ostili.", "Sulle Alpi trovò | NEVE, FRANE | e tribù ostili.", 0),
    (6, "Secondo lo storico Livio, per spaccare le rocce usò fuoco e aceto.", "Secondo lo storico Livio, | per spaccare le rocce | usò FUOCO E ACETO.", 0),
    (7, "In circa quindici giorni arrivò in Italia, ma perse migliaia di uomini.", "In circa 15 giorni | arrivò in Italia, | ma perse | MIGLIAIA di uomini.", 0),
    (8, "E degli elefanti, dopo il primo inverno, ne restò vivo solo uno.", "E degli elefanti, | dopo il primo inverno, | ne restò vivo | SOLO UNO.", 0),
    (9, "Eppure, con quell'esercito, tenne Roma col fiato sospeso per quindici anni...", "Eppure, | con quell'esercito, | tenne Roma col fiato sospeso | per 15 anni...", 0),
]
HEAD = {
    1: [("37 ELEFANTI", 140, "w"), ("sulle Alpi", 100, "g")],
    2: [("ANNIBALE", 170, "r"), ("il terrore di Roma", 80, "w")],
    3: [("218 a.C.", 180, "g"), ("dalla Spagna", 90, "w")],
    4: [("ZATTERE", 170, "w"), ("per gli elefanti", 86, "g")],
    5: [("NEVE E FRANE", 130, "w"), ("sulle Alpi", 96, "c")],
    6: [("FUOCO E ACETO", 120, "r"), ("per rompere le rocce", 74, "w")],
    7: [("15 GIORNI", 160, "g"), ("e migliaia di morti", 80, "w")],
    8: [("SOLO UNO", 170, "r"), ("degli elefanti", 90, "w")],
    9: [("37 ELEFANTI", 140, "w"), ("sulle Alpi", 100, "g")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .4), 3: (3, .5, .5), 4: (4, .5, .5), 5: (5, .5, .5),
             6: (6, .5, .5), 7: (7, .5, .5), 8: (7, .5, .55, 1.3, 1.15), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output005.mp3"
TAIL = 0.25
