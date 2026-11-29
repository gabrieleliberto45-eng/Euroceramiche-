# CURIOSITÀ (cibo). Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "Le carote, una volta, non erano arancioni.", "Le carote, | una volta, | NON erano ARANCIONI.", 0),
    (2, "Erano viola, gialle, a volte bianche.", "Erano VIOLA, | gialle, | a volte bianche.", 0),
    (3, "Le prime carote coltivate arrivano dall'Asia centrale, più di mille anni fa.", "Le prime carote coltivate | arrivano dall'Asia centrale, | più di 1.000 ANNI fa.", 0),
    (4, "Quelle arancioni si diffondono molto più tardi, tra il Cinquecento e il Seicento, nei Paesi Bassi.", "Quelle arancioni | si diffondono molto più tardi, | tra '500 e '600, | nei PAESI BASSI.", 0),
    (5, "Gli agricoltori olandesi selezionarono le varietà più dolci e più arancioni.", "Gli agricoltori olandesi | selezionarono | le varietà più DOLCI | e più arancioni.", 0),
    (6, "Si racconta che fosse un omaggio alla casata d'Orange, ma è solo una leggenda.", "Si racconta | che fosse un omaggio | alla casata d'Orange, | ma è solo una LEGGENDA.", 0),
    (7, "Il colore arancione viene dal betacarotene, lo stesso che il corpo trasforma in vitamina A.", "Il colore arancione | viene dal BETACAROTENE, | lo stesso che il corpo | trasforma in vitamina A.", 0),
    (8, "E le carote viola esistono ancora: le trovi anche al supermercato.", "E le carote viola | esistono ancora: | le trovi anche | al SUPERMERCATO.", 0),
    (9, "Quindi la prossima volta che mangi una carota arancione, ricorda...", "Quindi la prossima volta | che mangi | una carota arancione, | ricorda...", 0),
]
HEAD = {
    1: [("NON ERANO", 150, "w"), ("ARANCIONI", 150, "g")],
    2: [("VIOLA", 190, "c"), ("e gialle", 100, "w")],
    3: [("1.000 ANNI FA", 130, "g"), ("dall'Asia centrale", 80, "w")],
    4: [("OLANDA", 180, "g"), ("tra '500 e '600", 90, "w")],
    5: [("SELEZIONATE", 140, "w"), ("le più dolci", 96, "g")],
    6: [("LEGGENDA", 160, "r"), ("la casata d'Orange", 80, "w")],
    7: [("BETACAROTENE", 130, "g"), ("diventa vitamina A", 80, "w")],
    8: [("ANCORA OGGI", 140, "w"), ("al supermercato", 90, "c")],
    9: [("NON ERANO", 150, "w"), ("ARANCIONI", 150, "g")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (5, .5, .5),
             6: (6, .5, .5), 7: (7, .5, .5), 8: (8, .5, .5), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output008.mp3"
TAIL = 0.25
