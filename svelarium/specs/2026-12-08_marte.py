# SPAZIO (foto NASA vere: Hubble, Mars 2020/Perseverance, HiRISE). Pubblico dominio NASA/JPL-Caltech/STScI.
LINES = [
    (1, "Quanto ci metteresti ad arrivare su Marte?", "Quanto ci metteresti | ad arrivare | su MARTE?", 0),
    (2, "Dipende dal giorno in cui parti, perché Marte non sta mai fermo.", "Dipende dal giorno | in cui parti, | perché Marte | non sta mai FERMO.", 0),
    (3, "Quando è vicino, è a cinquantacinque milioni di chilometri. Quando è lontano, a quattrocento milioni.", "Quando è vicino, | è a 55 MILIONI di km. | Quando è lontano, | a 400 MILIONI.", 0),
    (4, "Così si parte solo quando i pianeti sono allineati bene: una volta ogni ventisei mesi.", "Così si parte solo | quando i pianeti | sono allineati bene: | una volta ogni | 26 MESI.", 0),
    (5, "Il rover Perseverance è partito il trenta luglio duemilaventi.", "Il rover | PERSEVERANCE | è partito il | 30 luglio 2020.", 0),
    (6, "Ha viaggiato in curva attorno al Sole, per quasi quattrocentosettanta milioni di chilometri.", "Ha viaggiato | in CURVA | attorno al Sole, | per quasi | 470 MILIONI di km.", 0),
    (7, "Dopo duecentotré giorni, quasi sette mesi, ha toccato il suolo.", "Dopo 203 GIORNI, | quasi 7 MESI, | ha toccato | il suolo.", 0),
    (8, "Ecco la sua prima foto a colori da Marte.", "Ecco la sua | PRIMA FOTO | a colori | da Marte.", 0),
    (9, "E da lassù, la Terra è un puntino: un tuo messaggio a casa impiegherebbe fino a ventidue minuti.", "E da lassù, | la Terra è un PUNTINO: | un tuo messaggio a casa | impiegherebbe fino a | 22 MINUTI.", 0),
    (10, "Quindi, se partissi oggi...", "Quindi, | se partissi oggi...", 0),
]
HEAD = {
    1: [("MARTE", 190, "r"), ("quanto ci metti?", 100, "w")],
    2: [("NON STA", 150, "w"), ("MAI FERMO", 130, "r")],
    3: [("55 MILIONI", 140, "g"), ("o 400 milioni di km", 80, "w")],
    4: [("OGNI 26 MESI", 120, "c"), ("si può partire", 100, "w")],
    5: [("30/7/2020", 150, "w"), ("si parte", 110, "g")],
    6: [("470 MILIONI", 130, "g"), ("di km in curva", 100, "w")],
    7: [("203 GIORNI", 150, "r"), ("quasi 7 mesi", 110, "w")],
    8: [("PRIMA FOTO", 140, "c"), ("da Marte", 110, "w")],
    9: [("22 MINUTI", 150, "g"), ("per un messaggio", 96, "w")],
    10: [("MARTE", 190, "r"), ("quanto ci metti?", 100, "w")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.15), 2: (1, .6, .45, 1.3, 1.1), 3: (3, .3, .5, 1.1, 1.3), 4: (3, .7, .45, 1.2, 1.0),
             5: (2, .5, .5, 1.0, 1.2), 6: (3, .72, .45, 1.4, 1.2), 7: (5, .55, .5), 8: (4, .5, .5),
             9: (6, .5, .5, 1.0, 1.15), 10: (1, .5, .5, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
