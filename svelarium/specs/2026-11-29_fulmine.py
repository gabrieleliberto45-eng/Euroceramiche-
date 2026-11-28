# CURIOSITÀ. Immagini: ricostruzioni generate con IA.
LINES = [
    (1, "Un fulmine è cinque volte più caldo della superficie del Sole.", "Un fulmine è | 5 VOLTE più caldo | della superficie del Sole.", 0),
    (1, "Quasi trentamila gradi, in una frazione di secondo.", "Quasi 30.000 GRADI, | in una frazione di secondo.", 0),
    (2, "L'aria intorno si scalda così in fretta che esplode.", "L'aria intorno | si scalda così in fretta | che ESPLODE.", 0),
    (3, "Ed è quell'esplosione il tuono che senti.", "Ed è quell'esplosione | il TUONO che senti.", 0),
    (4, "Ogni secondo, sulla Terra, si accendono circa quaranta fulmini.", "Ogni secondo, | sulla Terra, | si accendono circa | 40 FULMINI.", 0),
    (5, "E un fulmine può colpire due volte lo stesso posto.", "E un fulmine può colpire | DUE VOLTE | lo stesso posto.", 0),
    (6, "A New York, l'Empire State Building viene colpito più di venti volte all'anno.", "A New York, | l'Empire State Building | viene colpito | più di 20 VOLTE all'anno.", 0),
    (7, "Per sapere quanto è lontano un temporale, conta i secondi tra il lampo e il tuono, e dividi per tre: sono i chilometri.", "Per sapere quanto è lontano | un temporale, | conta i secondi | tra il lampo e il tuono, | e DIVIDI PER TRE: | sono i chilometri.", 0),
    (8, "Ma la prossima volta che vedi un lampo, ricorda...", "Ma la prossima volta | che vedi un lampo, | ricorda...", 0),
]
HEAD = {
    1: [("5 VOLTE", 170, "w"), ("più caldo del Sole", 86, "g")],
    2: [("30.000 GRADI", 130, "r"), ("l'aria esplode", 90, "w")],
    3: [("IL TUONO", 160, "w"), ("è un'esplosione", 86, "c")],
    4: [("40 FULMINI", 150, "g"), ("ogni secondo", 90, "w")],
    5: [("DUE VOLTE", 160, "w"), ("lo stesso posto", 86, "g")],
    6: [("20 VOLTE", 170, "c"), ("all'anno", 100, "w")],
    7: [("DIVIDI PER 3", 140, "g"), ("i secondi tra lampo e tuono", 58, "w")],
    8: [("5 VOLTE", 170, "w"), ("più caldo del Sole", 86, "g")],
}
SCENE_IMG = {1: (1, .5, .5, 1.0, 1.08), 2: (2, .5, .5), 3: (3, .5, .5), 4: (4, .5, .5), 5: (5, .5, .5),
             6: (6, .5, .5), 7: (7, .5, .5), 8: (1, .5, .5, 1.08, 1.0)}
SONG = "output008.mp3"
TAIL = 0.25
