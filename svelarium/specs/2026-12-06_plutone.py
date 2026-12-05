# SPAZIO (foto NASA vere, New Horizons). Immagini: NASA/JHUAPL/SwRI (pubblico dominio).
LINES = [
    (1, "Plutone ha un cuore.", "PLUTONE | ha un CUORE.", 0),
    (2, "E l'abbiamo visto solo undici anni fa.", "E l'abbiamo visto | solo 11 ANNI FA.", 0),
    (3, "Era il quattordici luglio duemilaquindici: la sonda New Horizons ci passò accanto, dopo nove anni di viaggio.", "Era il | 14 luglio 2015: | la sonda NEW HORIZONS | ci passò accanto, | dopo 9 anni di viaggio.", 0),
    (4, "Su questo pianeta nano scoprì un enorme cuore bianco, largo circa millecinquecento chilometri.", "Su questo pianeta nano | scoprì un enorme | CUORE BIANCO, | largo circa | 1.500 KM.", 0),
    (5, "Metà del cuore è un ghiacciaio di azoto congelato, che si rimescola lentamente.", "Metà del cuore | è un ghiacciaio | di AZOTO congelato, | che si rimescola | lentamente.", 0),
    (6, "Non ha crateri: vuol dire che è giovanissimo.", "Non ha crateri: | vuol dire che è | GIOVANISSIMO.", 0),
    (7, "Intorno ci sono montagne di ghiaccio, alte chilometri.", "Intorno ci sono | MONTAGNE DI GHIACCIO, | alte chilometri.", 0),
    (8, "Porta il nome di Clyde Tombaugh, l'uomo che scoprì Plutone nel millenovecentotrenta.", "Porta il nome di | CLYDE TOMBAUGH, | l'uomo che scoprì Plutone | nel 1930.", 0),
    (9, "Una parte delle sue ceneri è a bordo della sonda, e ha viaggiato fin lì.", "Una parte delle sue | CENERI | è a bordo della sonda, | e ha viaggiato | FIN LÌ.", 0),
    (10, "Ed è per questo che, quando lo guardi...", "Ed è per questo che, | quando lo guardi...", 0),
]
HEAD = {
    1: [("PLUTONE", 170, "w"), ("ha un CUORE", 110, "r")],
    2: [("11 ANNI FA", 150, "g")],
    3: [("NEW HORIZONS", 120, "c"), ("9 anni di viaggio", 86, "w")],
    4: [("1.500 KM", 170, "w"), ("di cuore bianco", 90, "g")],
    5: [("AZOTO", 190, "c"), ("congelato", 110, "w")],
    6: [("ZERO CRATERI", 120, "w"), ("giovanissimo", 100, "g")],
    7: [("MONTAGNE", 160, "w"), ("di ghiaccio", 110, "c")],
    8: [("TOMBAUGH", 160, "g"), ("lo scoprì nel 1930", 84, "w")],
    9: [("LE SUE CENERI", 120, "r"), ("sono a bordo", 100, "w")],
    10: [("PLUTONE", 170, "w"), ("ha un CUORE", 110, "r")],
}
SCENE_IMG = {1: (1, .55, .55, 1.0, 1.1), 2: (7, .7, .7), 3: (5, .5, .5), 4: (4, .4, .62, 1.0, 1.2), 5: (3, .5, .5),
             6: (4, .35, .68, 1.3, 1.6), 7: (3, .7, .4, 1.2, 1.0), 8: (1, .7, .65, 1.2, 1.4), 9: (7, .3, .3),
             10: (1, .55, .55, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
