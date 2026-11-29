# CURIOSITÀ (lingua italiana). Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "Ogni volta che dici ciao, stai dicendo: sono tuo schiavo.", "Ogni volta che dici CIAO, | stai dicendo: | sono tuo SCHIAVO.", 0),
    (2, "La parola viene dal veneziano.", "La parola | viene dal VENEZIANO.", 0),
    (3, "Nella Venezia di qualche secolo fa, per salutare con rispetto si diceva: sciavo vostro.", "Nella Venezia | di qualche secolo fa, | per salutare con rispetto | si diceva: | S'CIAVO VOSTRO.", 0),
    (4, "Cioè: sono vostro schiavo, al vostro servizio.", "Cioè: | sono vostro schiavo, | al vostro servizio.", 0),
    (5, "Era un modo elegante per dire: ai vostri ordini.", "Era un modo elegante | per dire: | ai vostri ORDINI.", 0),
    (6, "Col tempo il vostro sparì, e sciavo diventò ciao.", "Col tempo | il vostro sparì, | e s'ciavo | diventò CIAO.", 0),
    (7, "Poi la parola uscì da Venezia e conquistò tutta l'Italia.", "Poi la parola | uscì da Venezia | e conquistò | tutta l'ITALIA.", 0),
    (8, "Oggi la usano in mezzo mondo: in Argentina chau, in Brasile tchau.", "Oggi la usano | in mezzo mondo: | in Argentina CHAU, | in Brasile TCHAU.", 0),
    (9, "E tutto è partito da uno schiavo...", "E tutto è partito | da uno schiavo...", 0),
]
HEAD = {
    1: [("CIAO", 200, "w"), ("vuol dire schiavo", 86, "r")],
    2: [("VENEZIA", 170, "g"), ("da qui è partito tutto", 70, "w")],
    3: [("S'CIAVO VOSTRO", 116, "w"), ("il saluto veneziano", 76, "g")],
    4: [("SCHIAVO", 170, "r"), ("al vostro servizio", 82, "w")],
    5: [("AI VOSTRI", 150, "w"), ("ORDINI", 150, "g")],
    6: [("S'CIAVO", 170, "w"), ("diventa CIAO", 100, "g")],
    7: [("TUTTA L'ITALIA", 120, "w"), ("lo adotta", 96, "g")],
    8: [("NEL MONDO", 150, "w"), ("chau, tchau", 100, "c")],
    9: [("CIAO", 200, "w"), ("vuol dire schiavo", 86, "r")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (3, .5, .4, 1.3, 1.15),
             6: (5, .5, .5), 7: (6, .5, .5), 8: (7, .5, .5), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output008.mp3"
TAIL = 0.25
