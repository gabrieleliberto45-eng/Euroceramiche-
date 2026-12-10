# SPAZIO (foto NASA/JPL-Caltech, Hubble, HiRISE). Luce Terra-Marte: 3-22 minuti; risposta fino a ~44 min.
LINES = [
    (1, "Se fossi su Marte e chiamassi casa, quanto dovresti aspettare?", "Se fossi su MARTE | e chiamassi casa, | quanto dovresti | ASPETTARE?", 0),
    (2, "Più di quanto pensi: anche la luce ci mette tempo.", "Più di quanto pensi: | anche la LUCE | ci mette tempo.", 0),
    (3, "Quando Marte è vicino, il tuo messaggio arriva in tre minuti; quando è lontano, in ventidue.", "Quando Marte è vicino, | il tuo messaggio arriva | in 3 MINUTI; | quando è lontano, | in 22.", 0),
    (4, "Per avere una risposta, quindi, potresti aspettare quarantaquattro minuti.", "Per avere | una risposta, | potresti aspettare | 44 MINUTI.", 0),
    (5, "Ecco perché i rover come Perseverance guidano da soli.", "Ecco perché | i ROVER | guidano | DA SOLI.", 0),
    (6, "Scelgono la strada con le loro telecamere, senza aspettare gli ordini dalla Terra.", "Scelgono la strada | con le loro TELECAMERE, | senza aspettare | gli ordini | dalla Terra.", 0),
    (7, "Gli ingegneri mandano i comandi una volta al giorno, e il rover li esegue da solo.", "Gli ingegneri | mandano i comandi | UNA VOLTA AL GIORNO, | e il rover | li esegue da solo.", 0),
    (8, "Se ti piacciono questi segreti, iscriviti.", "Se ti piacciono | questi segreti, | ISCRIVITI.", 0),
    (9, "Quindi, se fossi su Marte...", "Quindi, | se fossi su Marte...", 0),
]
HEAD = {
    1: [("DA MARTE", 160, "r"), ("chiami casa?", 110, "w")],
    2: [("LA LUCE", 170, "g"), ("ci mette tempo", 100, "w")],
    3: [("3-22 MINUTI", 140, "g"), ("per un messaggio", 96, "w")],
    4: [("44 MINUTI", 160, "r"), ("per una risposta", 96, "w")],
    5: [("GUIDANO", 160, "c"), ("DA SOLI", 140, "w")],
    6: [("TELECAMERE", 140, "w"), ("scelgono la strada", 86, "c")],
    7: [("1 VOLTA", 170, "g"), ("al giorno", 110, "w")],
    8: [("ISCRIVITI", 160, "r"), ("un segreto al giorno", 84, "w")],
    9: [("DA MARTE", 160, "r"), ("chiami casa?", 110, "w")],
}
SCENE_IMG = {1: (4, .5, .5, 1.0, 1.15), 2: (5, .5, .5, 1.0, 1.15), 3: (4, .6, .45, 1.3, 1.1), 4: (5, .5, .45, 1.2, 1.0),
             5: (1, .55, .5, 1.0, 1.15), 6: (6, .5, .5, 1.0, 1.2), 7: (1, .7, .45, 1.3, 1.1), 8: (7, .7, .5, 1.0, 1.15),
             9: (4, .5, .5, 1.1, 1.0)}
SONG = "output012.mp3"
TAIL = 0.25
