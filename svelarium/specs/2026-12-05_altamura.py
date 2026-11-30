# PREISTORIA (Italia). Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "In una grotta in Puglia c'è un uomo intrappolato nella roccia da più di centomila anni.", "In una grotta in Puglia | c'è un uomo | INTRAPPOLATO nella roccia | da più di 100.000 ANNI.", 0),
    (2, "È l'Uomo di Altamura.", "È l'UOMO DI ALTAMURA.", 0),
    (3, "Nel millenovecentonovantatré, alcuni speleologi scendono in una grotta vicino ad Altamura.", "Nel 1993, | alcuni speleologi | scendono in una grotta | vicino ad Altamura.", 0),
    (4, "Alla luce delle torce vedono un cranio, coperto di concrezioni di calcare.", "Alla luce delle torce | vedono un CRANIO, | coperto di concrezioni | di calcare.", 0),
    (5, "È uno scheletro quasi completo di Neanderthal.", "È uno scheletro | quasi completo | di NEANDERTHAL.", 0),
    (6, "Il calcare lo ha avvolto lentamente, come cera che cola: per questo è ancora lì, dove è morto.", "Il calcare lo ha avvolto | lentamente, | come cera che cola: | per questo è ANCORA LÌ, | dove è morto.", 0),
    (7, "Forse cadde in un pozzo naturale e non riuscì più a uscire.", "Forse cadde | in un pozzo naturale | e non riuscì più | a USCIRE.", 0),
    (8, "Nel duemilaquindici gli scienziati hanno estratto il suo DNA: uno dei più antichi mai letti di un Neanderthal.", "Nel 2015 | gli scienziati | hanno estratto il suo DNA: | uno dei più ANTICHI | mai letti.", 0),
    (9, "E da più di centomila anni, aspetta lì sotto...", "E da più di 100.000 anni, | aspetta | lì sotto...", 0),
]
HEAD = {
    1: [("INTRAPPOLATO", 130, "w"), ("da 100.000 anni", 90, "g")],
    2: [("ALTAMURA", 170, "g"), ("Puglia", 100, "w")],
    3: [("1993", 200, "g"), ("la scoperta", 96, "w")],
    4: [("UN CRANIO", 160, "w"), ("nella roccia", 96, "c")],
    5: [("NEANDERTHAL", 140, "g"), ("quasi completo", 90, "w")],
    6: [("ANCORA LÌ", 160, "w"), ("avvolto dal calcare", 80, "c")],
    7: [("INTRAPPOLATO", 130, "r"), ("in un pozzo", 96, "w")],
    8: [("IL SUO DNA", 150, "g"), ("uno dei più antichi", 80, "w")],
    9: [("INTRAPPOLATO", 130, "w"), ("da 100.000 anni", 90, "g")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (5, .5, .5),
             6: (5, .5, .6, 1.35, 1.2), 7: (6, .5, .5), 8: (7, .5, .5), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output005.mp3"
TAIL = 0.25
