"""The Elevator, parte 2 (scelta A: le mostri l'ultima foto). Da el1: i20=i10, i22=i13, i23=i14, c16=c16, c21=c05.
Al contrario: c26=c06 (la botola si apre), c31=c11 (la mano scende), c33=c13 (il lampo arriva alla fine), c29=primi 1,7 s di c09 avanti-indietro."""
SP = 1.12; TITLE = ("PART 2", "THE ELEVATOR"); PANEL = (68.68, 71.2, 74.0); WHISPER = (62.45, 65.95)
SH = [(0, "i01", 1.0, 1.22, .5, .5), (1.35, "i20", 1.0, 1.15, .5, .5), (2.65, "c16", 1.0, 1.2, .5, .45), (6.25, "c02", 1.0, 1.1, .5, .5),
      (9.9, "c16+2.6", 1.45, 1.6, .5, .62), (13.1, "c03", 1.0, 1.1, .5, .5), (14.75, "i04", 1.0, 1.35, .5, .4), (19.6, "c05", 1.0, 1.12, .5, .5),
      (22.3, "c26", 1.0, 1.15, .5, .3), (26.95, "c07", 1.0, 1.1, .5, .5), (31.42, "c21+2", 1.1, 1.2, .5, .5), (33.35, "c08", 1.0, 1.12, .5, .5),
      (37.95, "c29", 1.0, 1.25, .5, .5), (43.85, "i22", 1.0, 1.1, .5, .5), (45.35, "i10", 1.15, 1.3, .5, .5), (46.75, "c05+3", 1.05, 1.15, .5, .5),
      (48.7, "i10", 1.5, 1.7, .5, .5), (51.05, "c29+1.7", 1.5, 1.75, .75, .42), (53.65, "c31+0.4", 1.0, 1.12, .5, .4), (57.6, "c12", 1.0, 1.1, .5, .4),
      (62.45, "c12+3.1", 1.15, 1.35, .5, .3), (66.3, "c33+4.75", 1.25, 1.55, .66, .0), (68.68, "c12~", 1.1, 1.18, .5, .35)]
RATE = {"c08": .68, "c12": .65, "c33": .6, "c16": .9, "c07": .95}; PING = 2.4; SHAKE = ("c33",); DARK = ((43.62, 43.85),); FLASH = (2.65, 14.75, 67.5)
FIX = {"gray": "grey", "So,": "So..."}
RED = "four|camera|above|up|open|never|something|scratches|twice|five|three|inside|alive|before|another|flash|developing"
CARDS = (("You give him", "the camera", "i23", (.25, .35, .8), 1.4), ("You close", "the hatch", "i06", (.12, .08, .92), 1.7))
BIG, SMALL = (0, 6, 8, 14, 18, 21), (2, 3, 5, 7, 9, 10, 11, 12, 13, 16, 17, 19); HEART, STRINGS, TICKS = 14, 20, (5.6, 33.5)
QUIET = (38.0, 40.2)
def sfx(S):
    g = lambda t: t / SP
    for k in (2.65, 14.75, 67.5): S.add(g(k), S.noise(.09, 1500, 9000) * S.env(.09, .002, 45), .35)  # scatto
    for k, d in ((39.3, .7), (41.15, .55), (42.95, .6), (51.4, .7)): S.add(g(k), S.noise(d, 1800, 7500) * S.np.abs(S.np.sin(S.np.linspace(0, 26, int(d * S.SR)))) * S.env(d, .05, 2), .3)  # unghie sul metallo
    S.clang(g(22.35), .3); S.clang(g(34.0), .22); S.clang(g(36.3), .4); S.clang(g(43.65), .3); S.clang(g(53.7), .35); S.roar(g(65.6), 2.2, .5)
