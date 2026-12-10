# SPAZIO/SPACEX (foto NASA/KSC e NASA HQ, pubblico dominio; NON foto SpaceX Flickr). Record B1067: 37 voli (nov 2026), progettato per 10.
LINES = [
    (1, "Quante volte può volare lo stesso razzo?", "Quante volte | può volare | lo stesso RAZZO?", 0),
    (2, "Per decenni, quasi tutti i razzi volavano una volta sola, e poi finivano in mare.", "Per decenni, | quasi tutti i razzi | volavano | UNA VOLTA SOLA, | e poi finivano in mare.", 0),
    (3, "SpaceX ha cambiato tutto con il Falcon nove.", "SPACEX | ha cambiato tutto | con il FALCON 9.", 0),
    (4, "Dopo il lancio, il primo stadio, alto come un palazzo di quindici piani, torna indietro.", "Dopo il lancio, | il primo stadio, | alto come un palazzo | di 15 PIANI, | TORNA INDIETRO.", 0),
    (5, "Riaccende i motori, apre le zampe e atterra in piedi.", "Riaccende i motori, | apre le zampe | e ATTERRA | in piedi.", 0),
    (6, "Il record? Lo stesso razzo è volato trentasette volte.", "Il record? | Lo stesso razzo | è volato | 37 VOLTE.", 0),
    (7, "Era stato progettato per volarne dieci.", "Era stato progettato | per volarne | 10.", 0),
    (8, "Così un lancio costa molto meno, e oggi porta anche gli astronauti della NASA.", "Così un lancio | costa molto meno, | e oggi porta anche | gli ASTRONAUTI | della NASA.", 0),
    (9, "Se ti piacciono questi segreti, iscriviti.", "Se ti piacciono | questi segreti, | ISCRIVITI.", 0),
    (10, "Allora, secondo te...", "Allora, | secondo te...", 0),
]
HEAD = {
    1: [("STESSO RAZZO", 130, "w"), ("quante volte?", 110, "g")],
    2: [("1 VOLTA", 170, "r"), ("e poi in mare", 100, "w")],
    3: [("SPACEX", 180, "w"), ("Falcon 9", 120, "c")],
    4: [("TORNA", 180, "g"), ("INDIETRO", 140, "w")],
    5: [("ATTERRA", 170, "w"), ("in piedi", 120, "g")],
    6: [("37 VOLTE", 170, "g"), ("lo stesso razzo", 100, "w")],
    7: [("ERA PER 10", 150, "w"), ("voli", 110, "r")],
    8: [("ASTRONAUTI", 140, "c"), ("della NASA", 110, "w")],
    9: [("ISCRIVITI", 160, "r"), ("un segreto al giorno", 84, "w")],
    10: [("STESSO RAZZO", 130, "w"), ("quante volte?", 110, "g")],
}
SCENE_IMG = {1: (3, .5, .5, 1.0, 1.15), 2: (1, .5, .5, 1.0, 1.15), 3: (5, .5, .5, 1.0, 1.15), 4: (5, .45, .45, 1.3, 1.1),
             5: (7, .5, .5, 1.0, 1.15), 6: (4, .5, .5, 1.0, 1.15), 7: (3, .5, .45, 1.3, 1.1), 8: (6, .5, .5, 1.0, 1.15),
             9: (4, .5, .5, 1.2, 1.0), 10: (3, .5, .5, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
