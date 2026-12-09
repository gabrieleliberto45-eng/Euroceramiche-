# SPAZIO (foto NASA vere: Luna LRO/GSFC, Artemis II, Galileo, Apollo 11 e 17). Pubblico dominio NASA.
# Calcoli: 384.400 km / 5 km/h = 76.880 h = 8,8 anni; 8 h al giorno = 26,3 anni; 100 km/h = 160 giorni;
# 900 km/h = 17,8 giorni; Apollo 11 in orbita lunare dopo ~3 giorni e 4 ore; luce 1,28 s.
LINES = [
    (1, "Quanto ci metteresti ad arrivare sulla Luna a piedi?", "Quanto ci metteresti | ad arrivare | sulla LUNA | a PIEDI?", 0),
    (2, "La Luna è a trecentottantaquattromila chilometri da te.", "La Luna è a | 384.000 KM | da te.", 0),
    (3, "Camminando a cinque chilometri all'ora, senza mai fermarti, ci metteresti quasi nove anni.", "Camminando a | 5 km all'ora, | senza mai fermarti, | ci metteresti quasi | 9 ANNI.", 0),
    (4, "Se invece camminassi otto ore al giorno, come un lavoro, servirebbero ventisei anni.", "Se invece camminassi | 8 ORE al giorno, | come un lavoro, | servirebbero | 26 ANNI.", 0),
    (5, "In auto, a cento all'ora, ci vorrebbero cinque mesi.", "In AUTO, | a 100 all'ora, | ci vorrebbero | 5 MESI.", 0),
    (6, "Con un aereo di linea, circa diciotto giorni.", "Con un AEREO | di linea, | circa 18 GIORNI.", 0),
    (7, "Gli astronauti dell'Apollo undici ci arrivarono in poco più di tre giorni.", "Gli astronauti | dell'APOLLO 11 | ci arrivarono | in poco più di | 3 GIORNI.", 0),
    (8, "Ma la luce fa lo stesso viaggio in poco più di un secondo.", "Ma la LUCE | fa lo stesso viaggio | in poco più di | 1 SECONDO.", 0),
    (9, "Per questo, quando guardi la Luna, la vedi com'era un secondo fa.", "Per questo, | quando guardi la Luna, | la vedi com'era | UN SECONDO FA.", 0),
    (10, "Quindi, se uscissi di casa adesso...", "Quindi, | se uscissi di casa | adesso...", 0),
]
HEAD = {
    1: [("A PIEDI", 170, "w"), ("fino alla LUNA?", 100, "c")],
    2: [("384.000 KM", 140, "g"), ("da te", 110, "w")],
    3: [("9 ANNI", 190, "r"), ("senza mai fermarti", 84, "w")],
    4: [("26 ANNI", 180, "r"), ("8 ore al giorno", 96, "w")],
    5: [("IN AUTO", 150, "w"), ("5 MESI", 130, "g")],
    6: [("IN AEREO", 150, "w"), ("18 GIORNI", 130, "g")],
    7: [("APOLLO 11", 150, "c"), ("3 giorni", 110, "w")],
    8: [("LA LUCE", 160, "g"), ("1 secondo", 110, "w")],
    9: [("UN SECONDO FA", 110, "c"), ("la vedi così", 100, "w")],
    10: [("A PIEDI", 170, "w"), ("fino alla LUNA?", 100, "c")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.15), 2: (3, .45, .55, 1.0, 1.2), 3: (6, .5, .5, 1.0, 1.15), 4: (7, .2, .55, 1.2, 1.0),
             5: (4, .5, .5, 1.0, 1.15), 6: (2, .5, .5, 1.0, 1.15), 7: (5, .5, .5, 1.0, 1.2), 8: (3, .3, .65, 1.2, 1.4),
             9: (1, .5, .5, 1.3, 1.1), 10: (1, .5, .5, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
