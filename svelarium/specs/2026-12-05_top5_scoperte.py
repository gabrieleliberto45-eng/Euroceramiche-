# TOP 5 (scienza). Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "Cinque scoperte fatte per sbaglio che hanno cambiato il mondo.", "Cinque scoperte | fatte per SBAGLIO | che hanno cambiato il mondo.", 0),
    (1, "Resta fino al numero uno.", "Resta fino | al numero uno.", 0),
    (2, "Numero cinque: la gomma resistente.", "Numero cinque: | la GOMMA resistente.", 0),
    (2, "Nel milleottocentotrentanove Charles Goodyear fa cadere per sbaglio gomma e zolfo su una stufa calda.", "Nel 1839 | Charles Goodyear | fa cadere per sbaglio | gomma e zolfo | su una stufa calda.", 0),
    (3, "Numero quattro: il Post-it.", "Numero quattro: | il POST-IT.", 0),
    (3, "Uno scienziato cercava una colla fortissima, e ne inventò una che si staccava subito.", "Uno scienziato cercava | una colla fortissima, | e ne inventò una | che si STACCAVA subito.", 0),
    (4, "Numero tre: il forno a microonde.", "Numero tre: | il forno a MICROONDE.", 0),
    (4, "Nel millenovecentoquarantacinque Percy Spencer lavora a un radar.", "Nel 1945 | Percy Spencer | lavora a un radar,", 0),
    (4, "E la barretta di cioccolato che ha in tasca si scioglie.", "e la barretta di cioccolato | che ha in tasca | si SCIOGLIE.", 0),
    (5, "Numero due: i raggi X.", "Numero due: | i RAGGI X.", 0),
    (5, "Nel milleottocentonovantacinque Wilhelm Röntgen vede brillare uno schermo dall'altra parte della stanza.", "Nel 1895 | Wilhelm Röntgen | vede BRILLARE uno schermo | dall'altra parte della stanza.", 0),
    (6, "Numero uno: la penicillina.", "Numero uno: | la PENICILLINA.", 0),
    (6, "Nel millenovecentoventotto Alexander Fleming torna dalle vacanze e trova una muffa che ha ucciso i batteri.", "Nel 1928 | Alexander Fleming | torna dalle vacanze | e trova una MUFFA | che ha ucciso i batteri.", 0),
    (6, "Da quella muffa nasce il primo antibiotico: ha salvato milioni di vite.", "Da quella muffa | nasce il primo antibiotico: | ha salvato | MILIONI DI VITE.", 0),
    (7, "Quale ti ha sorpreso di più?", "Quale ti ha sorpreso | di più?", 0),
]
HEAD = {
    1: [("TOP 5", 200, "g"), ("scoperte per SBAGLIO", 80, "w")],
    2: [("#5", 210, "g"), ("la gomma", 100, "w")],
    3: [("#4", 210, "g"), ("il Post-it", 100, "w")],
    4: [("#3", 210, "g"), ("il microonde", 96, "w")],
    5: [("#2", 210, "g"), ("i raggi X", 100, "w")],
    6: [("#1", 210, "r"), ("la penicillina", 96, "w")],
    7: [("TOP 5", 200, "g"), ("scoperte per SBAGLIO", 80, "w")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (5, .5, .5),
             6: (6, .5, .5), 7: (1, .5, .5, 1.08, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
