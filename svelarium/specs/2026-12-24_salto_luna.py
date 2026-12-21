# SPAZIO (foto NASA: Apollo 16 AS16-113-18339 John Young, Luna GSFC e000868, Marte PIA00407, Plutone PIA19952). Voce Piper.
# Altezza del salto ∝ 1/g: Luna 1,62 (x6), Marte 3,71 (x2,64 -> 1,3 m), Plutone 0,62 (x15,8 -> ~8 m, ~10 s in aria). Base 50 cm.
LINES = [
    (1, "Quanto in alto salteresti sulla Luna?", "Quanto in ALTO | salteresti | sulla LUNA?", 0),
    (2, "Se sulla Terra salti cinquanta centimetri, sulla Luna arrivi a tre metri.", "Se sulla Terra | salti 50 cm, | sulla Luna arrivi | a 3 METRI.", 0),
    (3, "Perché la gravità della Luna è sei volte più debole.", "Perché la gravità | della Luna | è 6 VOLTE | più debole.", 0),
    (4, "Qui l'astronauta John Young fa un salto mentre saluta la bandiera, nel millenovecentosettantadue.", "Qui l'astronauta | JOHN YOUNG | fa un salto | mentre saluta | la bandiera, | nel 1972.", 0),
    (5, "Su Marte arriveresti a circa un metro e trenta.", "Su MARTE | arriveresti | a circa | 1 METRO E 30.", 0),
    (6, "Invece su Plutone, quasi otto metri: più in alto di una casa di due piani.", "Invece | su PLUTONE, | quasi 8 METRI: | più in alto | di una casa | di due piani.", 0),
    (7, "Ma attenzione: per tornare giù ci metteresti quasi dieci secondi.", "Ma attenzione: | per tornare giù | ci metteresti | quasi 10 SECONDI.", 0),
    (8, "Se ti piacciono questi segreti, iscriviti.", "Se ti piacciono | questi segreti, | ISCRIVITI.", 0),
    (9, "Allora, quanto in alto salteresti tu?", "Allora, | quanto in alto | salteresti TU?", 0),
]
HEAD = {
    1: [("QUANTO IN ALTO", 140, "w"), ("salteresti sulla LUNA?", 90, "g")],
    2: [("3 METRI", 190, "g"), ("sulla Luna", 110, "w")],
    3: [("6 VOLTE", 180, "c"), ("meno gravità", 110, "w")],
    4: [("JOHN YOUNG", 150, "w"), ("Apollo 16, 1972", 100, "g")],
    5: [("1,3 METRI", 170, "g"), ("su Marte", 110, "w")],
    6: [("8 METRI", 190, "c"), ("su Plutone", 110, "w")],
    7: [("10 SECONDI", 170, "r"), ("per tornare giù", 100, "w")],
    8: [("ISCRIVITI", 160, "r"), ("un segreto al giorno", 84, "w")],
    9: [("QUANTO IN ALTO", 140, "w"), ("salteresti sulla LUNA?", 90, "g")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.15), 2: (1, .62, .5, 1.3, 1.1), 3: (2, .5, .5, 1.0, 1.15), 4: (1, .6, .5, 1.1, 1.35),
             5: (3, .5, .5, 1.0, 1.15), 6: (4, .5, .5, 1.0, 1.2), 7: (4, .5, .5, 1.25, 1.05), 8: (2, .5, .5, 1.15, 1.0),
             9: (1, .5, .5, 1.1, 1.0)}
SONG = "output008.mp3"
TAIL = 0.25
