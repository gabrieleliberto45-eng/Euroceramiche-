# SPAZIO (foto NASA vere: Juno, Hubble). Immagini: NASA/JPL-Caltech/SwRI/MSSS, NASA/ESA (pubblico dominio).
LINES = [
    (1, "Questa tempesta è più grande della Terra intera.", "Questa tempesta | è PIÙ GRANDE | della TERRA intera.", 0),
    (2, "Si chiama Grande Macchia Rossa, e si trova su Giove.", "Si chiama | GRANDE MACCHIA ROSSA, | e si trova | su GIOVE.", 0),
    (3, "Dentro, i venti superano i seicento chilometri orari.", "Dentro, i venti | superano i | 600 KM/H.", 0),
    (4, "La osserviamo senza interruzioni da quasi duecento anni, e non si è mai fermata.", "La osserviamo | da quasi 200 ANNI, | e non si è | MAI FERMATA.", 0),
    (5, "Nel duemiladiciassette la sonda Juno della NASA ci è passata sopra e ha scattato queste foto.", "Nel 2017 | la sonda JUNO | ci è passata sopra | e ha scattato | queste foto.", 0),
    (6, "Così si è scoperto che affonda nell'atmosfera per centinaia di chilometri.", "Così si è scoperto | che affonda | per CENTINAIA | di chilometri.", 0),
    (7, "Ma c'è un mistero: si sta restringendo.", "Ma c'è un mistero: | si sta | RESTRINGENDO.", 0),
    (8, "Nell'Ottocento era larga quasi tre Terre; oggi, poco più di una.", "Nell'Ottocento | era larga | quasi 3 TERRE; | oggi, | poco più di UNA.", 0),
    (9, "Nessuno sa se un giorno sparirà. Per ora, però...", "Nessuno sa | se un giorno | SPARIRÀ. | Per ora, però...", 0),
]
HEAD = {
    1: [("PIÙ GRANDE", 140, "r"), ("della Terra", 110, "w")],
    2: [("GIOVE", 200, "g"), ("Grande Macchia Rossa", 76, "w")],
    3: [("600 KM/H", 160, "r"), ("di vento", 100, "w")],
    4: [("200 ANNI", 160, "g"), ("e non si ferma", 90, "w")],
    5: [("JUNO", 200, "c"), ("NASA, 2017", 96, "w")],
    6: [("PROFONDA", 140, "w"), ("centinaia di km", 90, "g")],
    7: [("SI RESTRINGE", 120, "r")],
    8: [("3 TERRE", 170, "g"), ("oggi poco più di una", 76, "w")],
    9: [("PIÙ GRANDE", 140, "r"), ("della Terra", 110, "w")],
}
SCENE_IMG = {1: (2, .5, .5, 1.0, 1.12), 2: (3, .55, .5), 3: (1, .3, .45, 1.1, 1.3), 4: (4, .2, .5), 5: (3, .5, .5, 1.2, 1.0),
             6: (7, .7, .5), 7: (6, .62, .6, 1.2, 1.5), 8: (6, .5, .5), 9: (2, .5, .5, 1.12, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
