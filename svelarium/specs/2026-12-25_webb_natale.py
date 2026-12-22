# SPAZIO (foto NASA: lancio Webb NHQ202112250022/0011/0006, scudo e000964/e001285, specchio 1100790; Carina: NASA, ESA, CSA, STScI). Voce Piper.
# Webb: lancio 25/12/2021 con Ariane 5, ~10 miliardi di dollari, specchio 6,5 m con ~48 g d'oro, 344 single points of failure (NASA),
# L2 a ~1,5 milioni di km = ~4 volte la distanza della Luna.
LINES = [
    (1, "Il giorno di Natale, un grande regalo da dieci miliardi di dollari ha lasciato la Terra.", "Il giorno di NATALE, | un grande regalo da | 10 MILIARDI | di dollari | ha lasciato la Terra.", 0),
    (2, "Era il duemilaventuno, e in cima a questo razzo c'era il telescopio James Webb.", "Era il 2021, | e in cima | a questo razzo | c'era il telescopio | JAMES WEBB.", 0),
    (3, "Stava chiuso come un origami, perché aperto era troppo grande.", "Stava chiuso | come un ORIGAMI, | perché aperto | era troppo grande.", 0),
    (4, "Sullo specchio c'è oro vero, ma appena quarantotto grammi.", "Sullo specchio | c'è ORO VERO, | ma appena | 48 GRAMMI.", 0),
    (5, "Durante l'apertura nello spazio, c'erano trecentoquarantaquattro punti in cui non poteva sbagliare.", "Durante l'apertura | nello spazio, | c'erano 344 PUNTI | in cui non poteva | sbagliare.", 0),
    (6, "Nessuno poteva ripararlo: andava quattro volte più lontano della Luna.", "NESSUNO | poteva ripararlo: | andava 4 VOLTE | più lontano | della Luna.", 0),
    (7, "Invece ha funzionato, e ci ha regalato questa foto.", "Invece | ha FUNZIONATO, | e ci ha regalato | questa FOTO.", 0),
    (8, "Se ti piacciono questi segreti, iscriviti.", "Se ti piacciono | questi segreti, | ISCRIVITI.", 0),
    (9, "Tutto è cominciato così...", "Tutto è cominciato | così...", 0),
]
HEAD = {
    1: [("10 MILIARDI", 160, "g"), ("il regalo di Natale", 100, "w")],
    2: [("JAMES WEBB", 160, "w"), ("25 dicembre 2021", 100, "g")],
    3: [("ORIGAMI", 180, "c"), ("piegato nel razzo", 100, "w")],
    4: [("48 GRAMMI", 170, "g"), ("di oro vero", 110, "w")],
    5: [("344 PUNTI", 170, "r"), ("vietato sbagliare", 100, "w")],
    6: [("4 VOLTE", 180, "c"), ("più lontano della Luna", 86, "w")],
    7: [("QUESTA FOTO", 150, "g"), ("la Nebulosa Carena", 96, "w")],
    8: [("ISCRIVITI", 160, "r"), ("un segreto al giorno", 84, "w")],
    9: [("10 MILIARDI", 160, "g"), ("il regalo di Natale", 100, "w")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.15), 2: (2, .5, .5, 1.0, 1.2), 3: (3, .5, .5, 1.0, 1.15), 4: (4, .5, .5, 1.0, 1.15),
             5: (5, .5, .5, 1.0, 1.2), 6: (6, .5, .5, 1.0, 1.15), 7: (7, .35, .5, 1.0, 1.2), 8: (7, .7, .5, 1.15, 1.0),
             9: (1, .5, .5, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
