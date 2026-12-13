# PILOTA "Leo nel tempo" - Egitto (NON per Svelarium: prova per un possibile nuovo canale).
# Immagini IA gpt_image_2_6 con personaggio di riferimento (job 54b55f0f). Contenuto IA -> etichette IA true.
# Fatti: Grande Piramide ~2560 a.C., ~2,3 milioni di blocchi (~2,5 t in media); operai pagati a razioni
# (pane e birra), villaggio di Heit el-Ghurab, tombe degli operai a Giza (scoperte Hawass 2010), fratture guarite.
LINES = [
    (1, "Sono a Giza, nel duemilacinquecentosessanta avanti Cristo.", "Sono a Giza, | nel 2560 a.C.", 0),
    (2, "Davanti a me stanno costruendo la Grande Piramide.", "Davanti a me | stanno costruendo | la Grande Piramide.", 0),
    (3, "Due milioni di blocchi, ognuno pesante come due automobili.", "Due milioni di blocchi, | ognuno pesante | come due automobili.", 0),
    (4, "Ma questi operai non sono schiavi.", "Ma questi operai | NON sono schiavi.", 0),
    (5, "Ricevono una paga: pane e birra, ogni giorno.", "Ricevono una paga: | pane e birra, | ogni giorno.", 0),
    (6, "Vivono in un villaggio qui accanto, con medici che curano le loro ossa rotte.",
     "Vivono in un villaggio qui accanto, | con medici che curano | le loro ossa rotte.", 0),
    (7, "Quando muoiono, vengono sepolti vicino al loro faraone.", "Quando muoiono, | vengono sepolti | vicino al loro faraone.", 0),
    (8, "Iscriviti per il prossimo viaggio.", "Iscriviti | per il prossimo viaggio.", 0),
    (9, "Domani dove vado? Scrivilo nei commenti.", "Domani dove vado? | Scrivilo nei commenti.", 0),
]
HEAD = {
    1: [("GIZA", 170, "g"), ("2560 a.C.", 90, "w")],
    2: [("LA GRANDE", 120, "w"), ("PIRAMIDE", 140, "g")],
    3: [("2 MILIONI", 150, "g"), ("di blocchi", 76, "w")],
    4: [("NON", 170, "r"), ("schiavi", 90, "w")],
    5: [("PAGA", 160, "g"), ("pane e birra", 80, "w")],
    6: [("MEDICI", 150, "c"), ("per gli operai", 70, "w")],
    7: [("SEPOLTI", 140, "w"), ("accanto al faraone", 66, "g")],
    8: [("ISCRIVITI", 140, "r"), ("prossimo viaggio", 70, "w")],
    9: [("DOMANI", 150, "g"), ("dove vado?", 80, "w")],
}
SCENE_IMG = {1: (1, .5, .45, 1.0, 1.12), 2: (2, .5, .4, 1.0, 1.15), 3: (3, .5, .5), 4: (4, .5, .45, 1.0, 1.15),
             5: (5, .5, .5), 6: (6, .5, .5, 1.0, 1.15), 7: (7, .5, .5), 8: (2, .5, .35, 1.15, 1.0),
             9: (1, .5, .45, 1.12, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
