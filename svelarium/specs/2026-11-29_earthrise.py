# SPAZIO. Immagini: NASA (pubblico dominio), Apollo 8.
LINES = [
    (1, "Questa foto non doveva esistere.", "Questa foto | NON DOVEVA ESISTERE.", 0),
    (1, "Eppure ha cambiato il modo in cui guardiamo la Terra.", "Eppure ha cambiato | il modo in cui | guardiamo la Terra.", 0),
    (2, "È la vigilia di Natale del millenovecentosessantotto.", "È la vigilia di Natale | del 1968.", 0),
    (2, "Tre astronauti dell'Apollo otto sono i primi esseri umani a girare intorno alla Luna.", "Tre astronauti | dell'Apollo 8 | sono i PRIMI esseri umani | a girare intorno alla Luna.", 0),
    (3, "Stanno fotografando la superficie lunare, quando all'orizzonte spunta qualcosa.", "Stanno fotografando | la superficie lunare, | quando all'orizzonte | spunta QUALCOSA.", 0),
    (4, "La Terra. Piccola, blu, sola nel buio.", "La TERRA. | Piccola, blu, | sola nel buio.", 0),
    (5, "Bill Anders afferra la macchina fotografica e scatta.", "Bill Anders | afferra la macchina fotografica | e SCATTA.", 0),
    (6, "La chiamano Earthrise: il sorgere della Terra.", "La chiamano EARTHRISE: | il sorgere della Terra.", 0),
    (7, "Per la prima volta, tutti vedono quanto è fragile il nostro pianeta.", "Per la prima volta, | tutti vedono | quanto è FRAGILE | il nostro pianeta.", 0),
    (8, "Poco più di un anno dopo, si celebra la prima Giornata della Terra.", "Poco più di un anno dopo, | si celebra la prima | GIORNATA DELLA TERRA.", 0),
    (9, "E tutto grazie a uno scatto non previsto...", "E tutto grazie | a uno scatto | non previsto...", 0),
]
HEAD = {
    1: [("NON DOVEVA", 150, "w"), ("ESISTERE", 150, "g")],
    2: [("NATALE 1968", 130, "w"), ("Apollo 8", 100, "g")],
    3: [("LA LUNA", 170, "w"), ("da 110 km", 90, "c")],
    4: [("LA TERRA", 170, "c"), ("sola nel buio", 90, "w")],
    5: [("UN CLIC", 170, "g"), ("non previsto", 90, "w")],
    6: [("EARTHRISE", 160, "w"), ("il sorgere della Terra", 74, "c")],
    7: [("FRAGILE", 180, "r")],
    8: [("1970", 200, "g"), ("la prima Giornata della Terra", 56, "w")],
    9: [("NON DOVEVA", 150, "w"), ("ESISTERE", 150, "g")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .45, .5), 3: (3, .5, .5), 4: (6, .5, .5), 5: (4, .7, .5),
             6: (1, .5, .55, 1.3, 1.5), 7: (7, .5, .5), 8: (1, .5, .55, 1.6, 1.4), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
