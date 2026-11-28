# CURIOSITÀ. Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "Se mettessi l'Everest qui dentro, sparirebbe.", "Se mettessi l'Everest | qui dentro, | SPARIREBBE.", 0),
    (1, "E sopra la sua cima ci sarebbero ancora due chilometri d'acqua.", "E sopra la sua cima | ci sarebbero ancora | 2 KM d'acqua.", 0),
    (2, "È la Fossa delle Marianne, nell'Oceano Pacifico.", "È la FOSSA DELLE MARIANNE, | nell'Oceano Pacifico.", 0),
    (2, "Il punto più profondo della Terra: quasi undici chilometri.", "Il punto più profondo | della Terra: | quasi 11 KM.", 0),
    (3, "Laggiù è buio totale, e l'acqua è gelida.", "Laggiù è BUIO TOTALE, | e l'acqua è gelida.", 0),
    (4, "La pressione è più di mille volte quella in superficie: oltre una tonnellata su ogni centimetro quadrato.", "La pressione è | più di 1.000 volte | quella in superficie: | oltre una TONNELLATA | su ogni centimetro quadrato.", 0),
    (5, "Nel millenovecentosessanta, due uomini ci scesero dentro un batiscafo chiamato Trieste.", "Nel 1960, | due uomini ci scesero | dentro un batiscafo | chiamato TRIESTE.", 0),
    (6, "Impiegarono quasi cinque ore per toccare il fondo.", "Impiegarono quasi | 5 ORE | per toccare il fondo.", 0),
    (6, "E rimasero laggiù solo venti minuti.", "E rimasero laggiù | solo 20 minuti.", 0),
    (7, "Eppure anche lì sotto c'è vita: piccoli crostacei che vivono nel buio.", "Eppure anche lì sotto | c'è VITA: | piccoli crostacei | che vivono nel buio.", 0),
    (8, "Ma gli scienziati ci hanno trovato anche un sacchetto di plastica.", "Ma gli scienziati | ci hanno trovato anche | un sacchetto di PLASTICA.", 0),
    (9, "Perfino nel punto più profondo del pianeta...", "Perfino nel punto | più profondo | del pianeta...", 0),
]
HEAD = {
    1: [("L'EVEREST", 170, "w"), ("ci sparirebbe dentro", 80, "c")],
    2: [("11 KM", 200, "g"), ("sotto il mare", 90, "w")],
    3: [("BUIO TOTALE", 130, "w"), ("e acqua gelida", 86, "c")],
    4: [("1 TONNELLATA", 130, "r"), ("su ogni centimetro quadrato", 56, "w")],
    5: [("1960", 200, "g"), ("il batiscafo Trieste", 80, "w")],
    6: [("5 ORE", 190, "w"), ("per toccare il fondo", 80, "g")],
    7: [("C'È VITA", 160, "g"), ("anche laggiù", 90, "w")],
    8: [("PLASTICA", 170, "r"), ("a 11 km di profondità", 70, "w")],
    9: [("L'EVEREST", 170, "w"), ("ci sparirebbe dentro", 80, "c")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (5, .5, .5),
             6: (6, .5, .5), 7: (7, .5, .5), 8: (8, .5, .5), 9: (1, .5, .5, 1.08, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
