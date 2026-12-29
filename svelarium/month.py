# Short dal 26/12/2026 al 24/1/2027, motore build2.py. Fatti verificati: vedi commento "F:" di ogni video.
# Foto NASA/ESO reali da work/lib (fetch_lib.py), clip IA "c:" (illustrazioni, dichiarate in descrizione).
def S(text, img, head=None, **k): return dict(text=text, img=img, head=head, **k)
GL = dict(fit=.98, z=(1.0, 1.12)); G2 = dict(fit=1.25, z=(1.0, 1.15))
VIDEOS = [
 # F: sonda Galileo 7/12/1995, 58 min di dati, ~23 atm e ~150 C (NASA); venti >400 km/h
 dict(id="d1226", song="output005.mp3", shots=[
  S("Se cadessi dentro Giove, non toccheresti mai terra.", "c:d1226", ("CADERE", "dentro GIOVE")),
  S("Perché una superficie, lì, non esiste: solo gas, sempre più denso.", ["PIA22692", "PIA22687"], ("NESSUN", "suolo")),
  S("Prima le nuvole, con venti da oltre {quattrocento|400} chilometri orari.", "PIA22692", ("400", "km/h di vento"), count=(0, 400, "#"), fy=.8, z=(1.5, 1.1)),
  S("Poi il buio totale, e un caldo da forno.", "c:d1226b", ("BUIO", "e caldo da forno")),
  S("Una sonda della NASA ci è entrata davvero, nel {millenovecentonovantacinque|1995}.", "PIA04866", ("1995", "sonda Galileo"), **GL),
  S("È durata {cinquantotto|58} minuti. Poi, il silenzio.", "PIA21775", ("58", "poi il silenzio"), count=(0, 58, "# MINUTI")),
  S("Tu quanto resisteresti? Scrivilo qui sotto.", "c:d1226", ("E TU?", "quanto resisti?"))]),
 # F: NASA Human exposure to vacuum: ~15 s coscienza; Jim LeBlanc 14/12/1966, saliva; sopravvivenza ~90-120 s
 dict(id="d1227", song="output008.mp3", shots=[
  S("Nello spazio, senza tuta, quanto dureresti?", "c:d1227", ("SENZA TUTA", "nello spazio")),
  S("Non esploderesti. E non congeleresti subito.", "S84-27018", ("NON", "esploderesti"), fx=.49, fy=.3, z=(1.9, 1.4)),
  S("Ma dopo circa {quindici|15} secondi perderesti i sensi.", "c:d1227", ("15", "e perdi i sensi"), count=(0, 15, "# SECONDI")),
  S("Nel {millenovecentosessantasei|1966}, in una camera a vuoto della NASA, a un tecnico si staccò il tubo della tuta.", "c:d1227b", ("1966", "è successo davvero")),
  S("L'ultima cosa che ricordava? La saliva che bolliva sulla lingua.", "c:d1227b", ("LA SALIVA", "che bolle"), z=(1.35, 1.6), fy=.3),
  S("Lo salvarono in tempo. Ma oltre i due minuti, quasi nessuna speranza.", "S84-27018", ("2 MINUTI", "il limite"), fx=.49, fy=.3, z=(1.3, 2.2), col=(255, 80, 70)),
  S("Tu usciresti a fare un giro? Sì o no?", "as17-148-22727", ("SÌ o NO?", "nei commenti"), **GL)]),
 # F: volume Giove ~1.300 Terre, Sole ~1,3 milioni (NASA)
 dict(id="d1228", song="output012.mp3", shots=[
  S("Quante Terre entrano dentro Giove?", "x", ("QUANTE", "TERRE in GIOVE?"), cmp=[("PIA04866", 740, "", 630, 880), ("as17-148-22727", 82, "TERRA", 120, 880)]),
  S("Dieci? Cento?", "c:d1228", ("10? 100?",)),
  S("No. Circa {milletrecento|1.300}.", "c:d1228", ("1300", "Terre intere"), count=(0, 1300, "#"), z=(1.2, 1.35)),
  S("La sola Macchia Rossa è più grande del nostro pianeta.", "PIA21775", ("1 TEMPESTA", "più grande della Terra")),
  S("Ma vicino al Sole, Giove è una pallina.", "x", ("GIOVE", "vicino al SOLE"), cmp=[("GSFC_20171208_Archive_e000920", 800, "", 650, 880), ("PIA04866", 78, "GIOVE", 120, 880)]),
  S("E dentro il Sole, di Terre, ne entrano {un milione e trecentomila|1.300.000}.", "GSFC_20171208_Archive_e000920", ("1300000", "Terre nel Sole"), count=(1300, 1300000, "#"), fit=1.3, z=(1.0, 1.2)),
  S("Ti senti piccolo? Dimmelo con una parola.", "eso_mw", ("NOI", "siamo qui"), z=(1.3, 1.0))]),
 # F: rotazione 1.670 km/h equatore x cos(42) = ~1.240; orbita 107.000 km/h (29,8 km/s); Sole nella galassia ~800.000 km/h
 dict(id="d1229", song="output005.mp3", shots=[
  S("Pensi di essere fermo? Sbagliato.", "c:d1229", ("SEI FERMO?", "no!")),
  S("In questo istante l'Italia gira a circa {milleduecento|1.200} chilometri orari.", "iss065e045974", ("1200", "km/h: l'Italia gira"), count=(0, 1200, "#"), crop=(.2, .1, .85, 1), fit=1.2, z=(1.0, 1.15)),
  S("E la Terra corre attorno al Sole a {centosettemila|107.000}.", "as17-148-22727", ("107000", "km/h attorno al Sole"), count=(1200, 107000, "#"), **GL),
  S("Da quando è iniziato questo video, hai già fatto quasi trecento chilometri.", "c:d1229", ("300 KM", "dall'inizio del video"), z=(1.1, 1.3)),
  S("Ma non è finita: tutto il Sistema Solare gira nella galassia a {ottocentomila|800.000}.", "eso_mw", ("800000", "km/h nella galassia"), count=(107000, 800000, "#"), z=(1.0, 1.35)),
  S("Non lo senti perché la velocità è costante, come in aereo.", "PIA04921", ("NON LO SENTI", "come in aereo"), z=(1.2, 1.0)),
  S("Te lo aspettavi? Sì o no?", "c:d1229", ("SÌ o NO?", "nei commenti"))]),
 # F: Artemis II, aprile 2026, 4 astronauti, 406.771 km, record precedente Apollo 13 (1970), rientro 10/4, quasi 10 giorni (NASA/PBS)
 dict(id="d1230", song="output012.mp3", shots=[
  S("Nessun essere umano è mai andato così lontano.", "art002e021007", ("NESSUNO", "mai così LONTANO"), fx=.5, z=(1.0, 1.2)),
  S("Nel {duemilaventisei|2026}, in quattro, sono arrivati a più di {quattrocentoseimila|406.000} chilometri dalla Terra.", "art002e015231", ("406000", "km dalla Terra"), count=(0, 406000, "#"), fx=.5, z=(1.35, 1.1)),
  S("Hanno battuto il record dell'Apollo {tredici|13}, che resisteva dal {millenovecentosettanta|1970}.", "c:d1230", ("RECORD", "dopo 56 anni")),
  S("Dietro la Luna sono rimasti soli: nessun contatto con la Terra.", "art002e021169", ("SILENZIO", "dietro la Luna"), fx=.75, z=(1.0, 1.25)),
  S("E questa foto è vera: laggiù ci siamo tutti noi.", "art002e021007", ("FOTO VERA", "quella è la Terra"), fx=.47, fy=.25, z=(1.9, 1.5)),
  S("Dopo quasi dieci giorni, erano di nuovo a casa.", "DSC_3427", ("10 GIORNI", "e di nuovo a casa")),
  S("Tu ci saliresti? Sì o no?", "art002e009567", ("SÌ o NO?", "nei commenti"), fx=.3)]),
 # F: ISS ~90 min/orbita, 16 albe al giorno, ~28.000 km/h; ora ufficiale UTC = Londra d'inverno
 dict(id="d1231", song="output008.mp3", shots=[
  S("C'è chi stasera vedrà il Capodanno dallo spazio.", "c:d1231", ("CAPODANNO", "nello SPAZIO")),
  S("La stazione spaziale fa il giro della Terra ogni {novanta|90} minuti.", "iss071e439624", ("90", "un giro della Terra"), count=(0, 90, "# MINUTI"), z=(1.0, 1.2)),
  S("Così, in un solo giorno, il Sole sorge {sedici|16} volte.", ["iss072e487315", "iss071e439624"], ("16", "in un giorno"), count=(0, 16, "# ALBE")),
  S("E la mezzanotte? La attraversano ancora, e ancora, e ancora.", "iss072e000922", ("MEZZANOTTE", "ancora e ancora")),
  S("Ma allora, a che ora brindano? All'ora di Londra, quando in Italia è già l'una.", "iss043e241729", ("L'UNA", "ora italiana"), fx=.45),
  S("Tu da dove brindi stasera? Scrivi la tua città.", "iss040e090718", ("E TU?", "scrivi la tua città"), fx=.3)]),
 # F: Piazzi, padre teatino, Osservatorio di Palermo 1/1/1801; pianeta nano 2006; sali di Occator (Dawn)
 dict(id="d0101", song="output012.mp3", shots=[
  S("Un prete, a Palermo, ha scoperto un pianeta.", "c:d0101", ("UN PRETE", "scopre un PIANETA")),
  S("Era il primo gennaio {milleottocentouno|1801}. Giuseppe Piazzi lo battezzò Cerere.", "PIA21906", ("CERERE", "1 gennaio 1801"), **GL),
  S("Per decenni finì nei libri, accanto a Marte e Giove.", ["PIA00407", "PIA04866"], ("PIANETA", "per decenni"), **GL),
  S("Poi lo declassarono: asteroide, e dal {duemilasei|2006} pianeta nano, come Plutone.", "PIA19952", ("DECLASSATO", "come Plutone"), col=(255, 80, 70), **GL),
  S("Ma guarda queste luci, in fondo al cratere.", "PIA19889", ("COSA SONO?", "queste luci"), z=(1.0, 1.7), fx=.47),
  S("È sale, lasciato da acqua salata risalita da sotto la crosta.", "PIA19889", ("SALE", "da acqua nascosta"), z=(1.8, 1.3), fx=.47),
  S("Per te Plutone è un pianeta? Sì o no?", "PIA19857", ("SÌ o NO?", "Plutone è un pianeta"), fit=1.6)]),
 # F: perielio 3/1/2027 02:33 UTC = 3:33 in Italia, 147,1 milioni km; afelio 152,1 (IMCCE)
 dict(id="d0102", song="output005.mp3", shots=[
  S("Stanotte la Terra sarà nel punto più vicino al Sole.", "c:d0102", ("STANOTTE", "siamo più vicini al SOLE")),
  S("{Cinque milioni|5 milioni} di chilometri più vicina che a luglio.", "PIA21958", ("5000000", "km più vicini"), count=(0, 5000000, "#"), crop=(0, .02, .5, .93)),
  S("E allora perché fa così freddo?", "c:d0102b", ("E IL FREDDO?",), col=(120, 225, 255)),
  S("Perché la distanza conta poco: conta l'inclinazione della Terra.", "as17-148-22727", ("23 GRADI", "di inclinazione"), **GL),
  S("D'inverno il Sole ci arriva basso, e le giornate sono corte.", "iss072e487315", ("SOLE BASSO", "giornate corte")),
  S("Infatti in Australia, adesso, sono tutti in spiaggia.", "c:d0102c", ("AUSTRALIA", "è piena estate")),
  S("Lo sapevi? Sì o no?", "GSFC_20171208_Archive_e000920", ("SÌ o NO?", "nei commenti"), **G2)]),
 # F: Valles Marineris 4.000 km, fino a 7 km (NASA); Roma-Dubai ~4.340 km; Monte Bianco 4.806 m; Grand Canyon ~1,6 km
 dict(id="d0103", song="output012.mp3", shots=[
  S("Ti affacceresti dal bordo del canyon più grande che conosciamo?", "c:d0103", ("IL CANYON", "più grande di tutti")),
  S("È questa cicatrice, su Marte: {quattromila|4.000} chilometri.", "PIA04304", ("4000", "km di spaccatura"), count=(0, 4000, "#"), **GL),
  S("Partendo da Roma, arriveresti quasi a Dubai.", "PIA00422", ("ROMA-DUBAI", "lungo così"), fx=.3, z=(1.0, 1.25)),
  S("In certi punti è profondo {sette|7} chilometri: il Monte Bianco ci starebbe dentro.", "c:d0103", ("7", "di profondità"), count=(0, 7, "# KM"), z=(1.2, 1.4)),
  S("Il Grand Canyon, a confronto, è un graffio.", "PIA00422", ("UN GRAFFIO", "il Grand Canyon"), fx=.6, z=(1.4, 1.1)),
  S("Non l'ha scavato un fiume: si è spaccata la crosta del pianeta.", "PIA04304", ("SPACCATO", "non scavato"), fit=1.7, z=(1.0, 1.3)),
  S("Allora, ti affacci? Sì o no?", "c:d0103", ("SÌ o NO?", "nei commenti"))]),
 # F: Europa: oceano ~2 volte l'acqua degli oceani terrestri; Europa Clipper lanciata 14/10/2024, arrivo aprile 2030 (NASA)
 dict(id="d0104", song="output008.mp3", shots=[
  S("Il posto migliore per cercare alieni forse non è Marte.", "c:d0104", ("ALIENI?", "non su MARTE")),
  S("È questa luna di Giove. Si chiama Europa.", "PIA19048", ("EUROPA", "luna di Giove"), fit=1.15, z=(1.0, 1.15)),
  S("Sotto il ghiaccio nasconde un oceano, con il doppio dell'acqua di tutti i nostri mari.", "x", ("2 VOLTE", "l'acqua della Terra"), cmp=[("as17-148-22727", 700, "TERRA", 400, 800), ("PIA00502c", 170, "EUROPA", 890, 1000)]),
  S("È un mare buio, che nessuno ha mai visto.", "c:d0104b", ("MAI VISTO", "da nessuno")),
  S("Ma una sonda della NASA è già in viaggio, e arriva nel {duemilatrenta|2030}.", "PIA19048", ("2030", "arriva la sonda"), count=(2024, 2030, "#x"), fit=1.8, z=(1.0, 1.2)),
  S("Secondo te, là sotto c'è vita? Sì o no?", "c:d0104b", ("SÌ o NO?", "c'è vita là sotto"))]),
 # F: Venera 13, 1/3/1982, 127 min (progetto 32), 457 C, 89 atm (~900 m d'acqua), foto a colori e microfoni; piombo fonde a 327 C
 dict(id="d0105", song="output005.mp3", shots=[
  S("Questa sonda è atterrata all'inferno. Ed è durata due ore.", "c:d0105", ("ATTERRATA", "all'INFERNO")),
  S("È Venere: più di {quattrocentocinquanta|450} gradi. Il piombo si scioglierebbe.", "PIA00104", ("450", "si scioglie il piombo"), count=(0, 450, "# GRADI"), **GL),
  S("E l'aria ti schiaccia, come a {novecento|900} metri sotto il mare.", "PIA00254", ("900 METRI", "sotto il mare"), fx=.5),
  S("Nel {millenovecentottantadue|1982} ci arrivò la sonda sovietica Venera {tredici|13}.", "c:d0105", ("1982", "Venera 13"), z=(1.25, 1.1)),
  S("Doveva resistere mezz'ora. Ne passarono più di due, scattando foto a colori.", "c:d0105", ("127", "invece di 32"), count=(32, 127, "# MINUTI"), z=(1.1, 1.4)),
  S("Registrò perfino i suoni.", "PIA00271", ("I SUONI", "di un altro mondo"), **G2),
  S("Tu dove andresti: Venere o Marte?", ["PIA00104", "PIA00407"], ("VENERE", "o MARTE?"), **GL)]),
 # F: Giotto vide probabilmente Halley nel 1301, Adorazione dei Magi, Scrovegni ~1303-05; sonda ESA Giotto 14/3/1986 a ~596 km; ritorno 2061 (ESA)
 dict(id="d0106", song="output012.mp3", shots=[
  S("Perché la stella dei Re Magi ha la coda? Forse per colpa di un pittore.", "c:d0106", ("LA COMETA", "dei RE MAGI")),
  S("Nel {milletrecentouno|1301} nel cielo d'Italia passa la cometa di Halley.", "c:d0106b", ("1301", "cometa di Halley")),
  S("La guarda, probabilmente, anche Giotto. E pochi anni dopo la dipinge sopra la capanna, a Padova.", "c:d0106b", ("GIOTTO", "la dipinge a Padova"), z=(1.15, 1.35)),
  S("Nel {millenovecentottantasei|1986} una sonda europea le passa accanto, a {seicento|600} chilometri.", "PIA17485", ("600", "km dalla cometa"), count=(5000, 600, "#"), fx=.7),
  S("Sai come si chiamava? Giotto.", "PIA17485", ("GIOTTO", "la sonda"), fx=.85, z=(1.5, 1.8), hit=True),
  S("La cometa tornerà nel {duemilasessantuno|2061}. Tu quanti anni avrai?", "c:d0106", ("2061", "quanti anni avrai?"), count=(2027, 2061, "#x"))]),
 # F: Galileo, Padova, 7/1/1610: tre "stelle", il 13/1 la quarta; satelliti visibili col binocolo (NASA)
 dict(id="d0107", song="output008.mp3", shots=[
  S("Quattro puntini hanno tolto la Terra dal centro dell'Universo.", "a:d0107b", ("4 PUNTINI", "che cambiano TUTTO"), z=(1.0, 1.25), fx=.6, fy=.49),
  S("È il {sette gennaio|7 gennaio} {milleseicentodieci|1610}. A Padova, un uomo punta il cannocchiale su Giove.", "c:d0107", ("PADOVA", "7 gennaio 1610")),
  S("Accanto vede tre stelline. Qualche notte dopo, sono quattro.", "a:d0107b", ("3… 4", "strane stelline"), z=(2.6, 3.4), fx=.44, fy=.49),
  S("Ma si spostano insieme a Giove. Non sono stelle.", "PIA04866", ("NON SONO", "stelle"), **GL),
  S("Sono le sue lune: Io, Europa, Ganimede, Callisto.", ["PIA00600"] + ["PIA01299"] * 4, ("4 LUNE", "di GIOVE"), per={1: dict(crop=(.018, .15, .222, .83), fit=.9), 2: dict(crop=(.233, .2, .42, .78), fit=.8), 3: dict(crop=(.437, .06, .705, .94), fit=1.0), 4: dict(crop=(.711, .1, .98, .9), fit=.95)}),
  S("Per la prima volta si vede qualcosa che non gira attorno alla Terra.", "as17-148-22727", ("ADDIO", "centro dell'Universo"), **GL),
  S("Quell'uomo era Galileo. E quelle lune le vedi anche tu, con un binocolo.", "PIA00600", ("GALILEO", "ti basta un binocolo"), crop=(.03, .02, .97, .98), fx=.7),
  S("Le hai mai viste? Sì o no?", "PIA19048", ("SÌ o NO?", "nei commenti"), **GL)]),
 # F: HD 189733 b: ~63 anni luce, >1.000 C, venti ~7.000 km/h, "possibly rains glass, sideways" (NASA Hubble 2013)
 dict(id="d0108", song="output005.mp3", shots=[
  S("Su questo pianeta potrebbe piovere vetro. Di traverso.", "c:d0108", ("PIOVE VETRO", "di traverso")),
  S("Da lontano è blu, come la Terra. Ma non è acqua.", "GSFC_20171208_Archive_e001427", ("È BLU", "ma non è acqua"), crop=(.25, 0, .85, .85), fit=1.15),
  S("Fa più di {mille|1.000} gradi.", "GSFC_20171208_Archive_e001427", ("1000", "e non è finita"), count=(0, 1000, "# GRADI"), crop=(.25, 0, .85, .85), fit=1.8),
  S("E il vento soffia a {settemila|7.000} chilometri orari.", "c:d0108", ("7000", "km/h di vento"), count=(1000, 7000, "#"), z=(1.2, 1.4)),
  S("Le gocce, secondo gli scienziati, sono minuscole schegge di vetro fuso.", "c:d0108", ("SCHEGGE", "di vetro fuso"), z=(1.5, 1.2), fy=.7),
  S("Per fortuna è a {sessantatré|63} anni luce da noi.", "eso_orion", ("63", "da noi"), count=(0, 63, "# ANNI LUCE")),
  S("Da uno a dieci, quanto ti spaventa?", "GSFC_20171208_Archive_e001427", ("DA 1 A 10", "quanto fa paura?"), crop=(.25, 0, .85, .85), fit=1.15)]),
 # F: pioggia di diamanti ipotizzata su Nettuno/Urano; esperimento laser SLAC 2017 (nanodiamanti dalla plastica)
 dict(id="d0109", song="output012.mp3", shots=[
  S("Su Nettuno, forse, piovono diamanti.", "c:d0109", ("DIAMANTI", "dal cielo di NETTUNO")),
  S("Dentro il pianeta la pressione è milioni di volte più forte che da noi.", "PIA01492", ("MILIONI", "di volte la pressione"), **GL),
  S("Così forte da spezzare le molecole, e schiacciare il carbonio in diamanti.", "c:d0109", ("CARBONIO", "schiacciato"), z=(1.2, 1.5)),
  S("Fantascienza? Nel {duemiladiciassette|2017} ci sono riusciti in laboratorio, con un laser.", "c:d0109b", ("2017", "fatto in laboratorio")),
  S("Laggiù cadrebbero per migliaia di chilometri, come grandine.", "PIA01492", ("GRANDINE", "di diamanti"), fit=1.8, z=(1.0, 1.4)),
  S("Se ne avessi uno, a chi lo regaleresti?", "c:d0109", ("A CHI", "lo regaleresti?"))]),
 # F: stella di neutroni: zolletta ~1 miliardo di tonnellate, ~20 km, >massa Sole (NASA); pulsar del Granchio ~30 giri/s
 dict(id="d0110", song="output005.mp3", shots=[
  S("Un cucchiaino di questa stella pesa un miliardo di tonnellate.", "c:d0110", ("1 MILIARDO", "di TONNELLATE")),
  S("Come una montagna intera, dentro il tuo caffè.", "c:d0110", ("UNA MONTAGNA", "nel caffè"), z=(1.25, 1.45)),
  S("È una stella di neutroni: quello che resta dopo un'esplosione come questa.", "GSFC_20171208_Archive_e000273", ("ESPLOSA", "nebulosa del Granchio")),
  S("Pesa più del Sole, ma è larga {venti|20} chilometri. Come una città.", "c:d0110b", ("20", "come una città"), count=(1000, 20, "# KM")),
  S("E quella nel Granchio gira su se stessa {trenta|30} volte al secondo.", "GSFC_20171208_Archive_e000273", ("30", "ogni secondo"), count=(0, 30, "# GIRI"), z=(1.5, 1.9), fx=.6),
  S("Ti fa più paura questa, o un buco nero?", ["GSFC_20171208_Archive_e000273", "eso_bh"], ("STELLA", "o BUCO NERO?"))]),
 # F: Apollo 13, 13/4/1970, ~320.000 km; filtro CO2 con cartone, sacchetti, nastro; ammaraggio 17/4; tutti e tre salvi (NASA)
 dict(id="d0111", song="output012.mp3", shots=[
  S("Tre uomini, un'esplosione, e casa è a {trecentomila|300.000} chilometri.", "c:d0111", ("300.000 KM", "da casa")),
  S("È l'Apollo {tredici|13}, aprile {millenovecentosettanta|1970}. L'ossigeno sta uscendo nello spazio.", "S70-34902", ("APOLLO 13", "ossigeno in fuga")),
  S("Niente più Luna. Adesso bisogna solo restare vivi.", "as13-59-8500", ("RESTARE", "VIVI"), col=(255, 80, 70)),
  S("L'aria diventa velenosa. E il filtro giusto non c'è.", "as13-59-8500", ("ARIA", "velenosa"), fx=.8, fy=.8, z=(1.3, 1.6)),
  S("Allora lo costruiscono: cartone, sacchetti e nastro adesivo. Eccolo, è quello vero.", "as13-62-8929", ("FOTO VERA", "cartone e nastro"), fy=.35, z=(1.0, 1.5)),
  S("Quattro giorni dopo cadono nel Pacifico. Vivi, tutti e tre.", ["S70-15530", "S70-35614"], ("VIVI", "tutti e tre")),
  S("Tu saresti rimasto calmo? Sì o no?", "S70-35614", ("SÌ o NO?", "saresti rimasto calmo"))]),
 # F: Betelgeuse: supernova entro ~100.000 anni, visibile di giorno; al posto del Sole supererebbe Marte; ALMA eso1726
 dict(id="d0112", song="output008.mp3", shots=[
  S("Questa stella esploderà. E la vedremo anche di giorno.", "c:d0112", ("ESPLODERÀ", "e la vedremo")),
  S("Si chiama Betelgeuse. Questa è la sua superficie, fotografata davvero.", "eso_betalma", ("FOTO VERA", "BETELGEUSE"), fit=1.2, z=(1.0, 1.15)),
  S("È così grande che, al posto del Sole, ingoierebbe la Terra e anche Marte.", "x", ("INGOIA", "Terra e Marte"), cmp=[("eso_betalma", 980, "BETELGEUSE", 540, 850), ("ring", 270, "TERRA", 540, 850), ("ring", 415, "MARTE", 540, 850)]),
  S("Stasera la trovi facilmente: è la stella arancione di Orione.", "c:d0112b", ("STASERA", "cercala in ORIONE")),
  S("Quando esploderà? Entro {centomila|100.000} anni. Per una stella, è domani.", "eso_betalma", ("100000", "o anche prima"), count=(0, 100000, "# ANNI"), fit=2.0, z=(1.0, 1.25)),
  S("Vorresti vederla? Sì o no?", "c:d0112", ("SÌ o NO?", "vorresti vederla"))]),
 # F: Fobos ~6.000 km dalla superficie, -1,8 m/secolo, impatto o anello in ~50 milioni di anni (NASA)
 dict(id="d0113", song="output005.mp3", shots=[
  S("Un giorno Marte potrebbe avere gli anelli.", "c:d0113", ("GLI ANELLI", "di MARTE")),
  S("Colpa di questa luna: Fobos.", "PIA10368", ("FOBOS", "luna di Marte"), fit=1.2, z=(1.0, 1.15)),
  S("Ogni secolo si avvicina di quasi due metri. Sta cadendo.", "PIA10368", ("2 METRI", "più giù ogni secolo"), fit=1.7, z=(1.0, 1.35)),
  S("È già a soli {seimila|6.000} chilometri. La nostra Luna è a {trecentottantaquattromila|384.000}.", "PIA00407", ("6000", "km da Marte"), count=(384000, 6000, "#"), **GL),
  S("Tra {cinquanta milioni|50 milioni} di anni si schianterà, oppure finirà in mille pezzi.", "c:d0113b", ("IN PEZZI", "tra 50 milioni di anni")),
  S("E quei pezzi diventerebbero un anello, come Saturno.", "c:d0113", ("UN ANELLO", "come Saturno"), z=(1.25, 1.05)),
  S("Marte con gli anelli: bello o brutto?", "c:d0113", ("BELLO", "o BRUTTO?"))]),
 # F: Titano: densita' aria ~4x, gravita' ~1/7, -179 C, laghi di metano; Huygens 14/1/2005 (NASA/ESA)
 dict(id="d0114", song="output012.mp3", shots=[
  S("Su questa luna potresti volare, sbattendo le braccia.", "c:d0114", ("VOLARE", "con le BRACCIA")),
  S("È Titano, la luna più grande di Saturno.", "PIA14602", ("TITANO", "luna di Saturno"), fit=1.9, z=(1.0, 1.15)),
  S("L'aria è quattro volte più densa della nostra, e tu peseresti sette volte meno.", "c:d0114", ("7 VOLTE", "più leggero"), z=(1.2, 1.35)),
  S("Il {quattordici gennaio duemilacinque|14 gennaio 2005} una sonda ci è atterrata. Questa è la foto vera.", "PIA06440", ("FOTO VERA", "il suolo di Titano"), crop=(.2, .03, .75, .66), fy=.6),
  S("Lassù piove metano, e ci sono laghi. A meno {centottanta|180} gradi.", "c:d0114b", ("-180", "e laghi di metano"), count=(0, -180, "# GRADI"), col=(120, 225, 255)),
  S("Quindi: ali, bombola, e una bella giacca. Ci vai? Sì o no?", "c:d0114", ("SÌ o NO?", "ci voleresti"))]),
 # F: odore sulle tute: carne scottata, metallo saldato, polvere da sparo (astronauti NASA); formiato di etile in Sgr B2 (IRAM 2009)
 dict(id="d0115", song="output008.mp3", shots=[
  S("Lo spazio ha un odore. E sa di bistecca bruciata.", "c:d0115", ("LO SPAZIO", "PUZZA?")),
  S("Lo raccontano gli astronauti, quando rientrano da una passeggiata.", "S84-27018", ("LO DICONO", "gli astronauti"), fx=.49, fy=.3, z=(1.2, 1.9)),
  S("L'odore resta sulle tute: carne alla griglia, metallo saldato, polvere da sparo.", "c:d0115", ("SULLE TUTE", "carne e metallo"), z=(1.2, 1.4)),
  S("Ma al centro della nostra galassia è ancora più strano.", "eso_mw", ("E AL CENTRO", "della galassia?"), z=(1.0, 1.4)),
  S("In una nube gigante c'è una molecola che si trova anche nei lamponi. E che profuma di rum.", "c:d0115b", ("LAMPONI", "e RUM")),
  S("Tu che odore ti aspettavi?", "eso_orion", ("E TU?", "che odore pensavi?"))]),
 # F: Parker 24/12/2024: ~692.000 km/h, 6,1 mln km, scudo 11,4 cm, >900 C davanti, ~temperatura ambiente dietro (NASA); Roma-Milano ~480 km
 dict(id="d0116", song="output005.mp3", shots=[
  S("Da Roma a Milano in due secondi e mezzo.", "c:d0116", ("ROMA-MILANO", "in 2 secondi e mezzo")),
  S("È la velocità della sonda Parker: {seicentonovantamila|690.000} chilometri orari.", "c:d0116", ("690000", "km/h: record assoluto"), count=(0, 690000, "#"), z=(1.2, 1.35)),
  S("Nessun oggetto costruito dall'uomo è mai andato più veloce.", "PIA21958", ("NESSUNO", "più veloce"), crop=(0, .02, .5, .93)),
  S("E lo fa sfiorando il Sole. Davanti, più di {novecento|900} gradi.", "GSFC_20171208_Archive_e000920", ("900", "sullo scudo"), count=(0, 900, "# GRADI"), fit=1.5, z=(1.0, 1.3)),
  S("Dietro uno scudo di {undici|11} centimetri, quasi la temperatura del tuo salotto.", "c:d0116b", ("11 CM", "ti separano dal Sole")),
  S("Con quella velocità, tu dove andresti?", "GSFC_20171208_Archive_e000920", ("E TU?", "dove andresti?"), **GL)]),
 # F: Viking 1, 25/7/1976, Cydonia, ~2 km; HiRISE 2007, PIA09654 (NASA)
 dict(id="d0117", song="output008.mp3", shots=[
  S("Questa foto è vera. È una faccia, su Marte.", "PIA01141", ("FOTO VERA", "una FACCIA su MARTE"), crop=(.44, .07, .64, .55), z=(1.0, 1.2)),
  S("La scatta una sonda della NASA, nel {millenovecentosettantasei|1976}. È lunga due chilometri.", "PIA01141", ("1976", "sonda Viking 1"), z=(1.0, 1.25), fx=.55),
  S("Occhi, naso, bocca. E c'è chi giura: l'hanno costruita gli alieni.", "PIA01141", ("ALIENI?", "in tanti ci credono"), crop=(.465, .12, .615, .48), z=(1.0, 1.25)),
  S("Poi un'altra sonda la fotografa di nuovo, molto più da vicino.", "PIA00407", ("ANNI DOPO", "da vicino"), **GL),
  S("Eccola. È una collina.", "PIA09654", ("UNA COLLINA",), z=(1.0, 1.2), hit=True),
  S("Era un gioco di ombre. E il tuo cervello, che vede facce ovunque.", ["PIA01141", "PIA09654"], ("OMBRE", "e il tuo cervello"), per={0: dict(crop=(.44, .07, .64, .55))}),
  S("Tu ci avevi creduto? Sì o no?", "PIA01141", ("SÌ o NO?", "ci avevi creduto"), crop=(.44, .07, .64, .55))]),
 # F: Apophis, venerdi' 13/4/2029, <32.000 km, ~340-375 m, visibile a occhio nudo in Europa, impatto escluso per almeno 100 anni (NASA/ESA)
 dict(id="d0118", song="output012.mp3", shots=[
  S("Venerdì {tredici aprile duemilaventinove|13 aprile 2029}, un asteroide sfiorerà la Terra.", "c:d0118", ("VENERDÌ 13", "aprile 2029")),
  S("Si chiama Apophis, come il dio egizio del caos.", "c:d0118", ("APOPHIS", "dio del caos"), z=(1.2, 1.4)),
  S("È largo più di tre campi da calcio.", "c:d0118b", ("3 CAMPI", "da calcio")),
  S("E passerà a meno di {trentaduemila|32.000} chilometri: più vicino di certi satelliti.", "as17-148-22727", ("32000", "km da noi"), count=(384000, 32000, "#"), **GL),
  S("Ci colpirà? No: per almeno cento anni, è escluso.", "as17-148-22727", ("NON CI COLPIRÀ", "tranquilli"), fit=1.6, z=(1.0, 1.2)),
  S("Ma dall'Italia potrai vederlo a occhio nudo.", "c:d0118c", ("LO VEDRAI", "a occhio nudo")),
  S("Con chi lo guarderesti? Taggalo qui sotto.", "c:d0118c", ("CON CHI", "lo guarderesti?"))]),
 # F: New Horizons 19/1/2006, ~58.000 km/h, orbita lunare in ~9 ore, Plutone 14/7/2015, ceneri di Tombaugh (NASA)
 dict(id="d0119", song="output005.mp3", shots=[
  S("Quanto ci vuole per arrivare alla Luna? A questa sonda, nove ore.", "a:d0119", ("9 ORE", "fino alla LUNA"), z=(1.0, 1.35), fy=.45),
  S("Agli astronauti dell'Apollo servirono tre giorni.", "as11-40-5903", ("3 GIORNI", "gli astronauti")),
  S("Il {diciannove gennaio duemilasei|19 gennaio 2006} New Horizons parte a {cinquantottomila|58.000} chilometri orari.", "KSC-06pd0068", ("58000", "km/h alla partenza"), count=(0, 58000, "#")),
  S("Supera la Luna, supera Giove. Eppure, per Plutone, servono nove anni e mezzo.", ["GSFC_20171208_Archive_e000868", "PIA04866", "PIA19952"], ("9 ANNI", "e mezzo"), **GL),
  S("E a bordo ci sono le ceneri dell'uomo che lo aveva scoperto.", "PIA19952", ("LE CENERI", "di chi lo scoprì"), fit=1.5, z=(1.0, 1.25)),
  S("Tu cosa manderesti nello spazio?", "PIA19857", ("E TU?", "cosa manderesti?"), fit=1.6)]),
 # F: 96 sacchetti di rifiuti umani (NASA), 2 palline da golf (Shepard, Apollo 14), foto di Duke (Apollo 16), retroriflettori ancora in uso
 dict(id="d0120", song="output008.mp3", shots=[
  S("Sulla Luna ci sono {novantasei|96} sacchetti di bisogni umani.", "c:d0120", ("96", "di… sì, quella"), count=(80, 96, "# SACCHETTI")),
  S("Li hanno lasciati gli astronauti dell'Apollo, per ripartire più leggeri.", "as11-40-5903", ("LASCIATI LÌ", "dagli astronauti")),
  S("Ma non c'è solo quello: ci sono due palline da golf.", "c:d0120b", ("2 PALLINE", "da GOLF")),
  S("E la foto della famiglia di un astronauta, appoggiata sulla polvere.", "a:d0120c", ("UNA FOTO", "della famiglia Duke")),
  S("Poi degli specchi, che usiamo ancora oggi per misurare quanto è lontana.", "as11-40-5948", ("SPECCHI", "usati ancora oggi"), fx=.45),
  S("Niente vento, niente pioggia: resteranno lì per milioni di anni.", "as16-113-18339", ("PER SEMPRE", "o quasi"), z=(1.0, 1.2)),
  S("Tu cosa lasceresti sulla Luna?", "GSFC_20171208_Archive_e000868", ("E TU?", "cosa lasceresti?"), **GL)]),
 # F: spaghettificazione; per buchi neri supermassicci le maree all'orizzonte sono deboli (NASA)
 dict(id="d0121", song="output005.mp3", shots=[
  S("Se cadessi in un buco nero, diventeresti uno spaghetto.", "c:d0121", ("SPAGHETTO", "in un BUCO NERO")),
  S("Non è uno scherzo: gli scienziati la chiamano spaghettificazione.", "PIA22355", ("SI CHIAMA", "spaghettificazione"), crop=(.12, .3, .72, 1), fit=1.15),
  S("I piedi verrebbero tirati molto più della testa. E tu ti allungheresti.", "c:d0121b", ("TI ALLUNGHI", "sempre di più")),
  S("Ma c'è un trucco: più il buco nero è grande, più è gentile.", "eso_bh", ("PIÙ GRANDE", "più gentile"), z=(1.3, 1.7)),
  S("In uno gigante passeresti il confine senza accorgertene.", "c:d0121", ("IL CONFINE", "non te ne accorgi"), z=(1.2, 1.6)),
  S("Solo che da lì non esce più niente. Nemmeno la luce.", "eso_bh", ("NIENTE ESCE", "nemmeno la luce"), z=(1.6, 2.6), col=(255, 80, 70)),
  S("Ci daresti un'occhiata? Sì o no?", "c:d0121", ("SÌ o NO?", "nei commenti"))]),
 # F: Andromeda ~2,5 mln anni luce, ~110 km/s = ~400.000 km/h; Sawala et al. 2025 (Nature Astronomy): ~50% in 10 miliardi di anni
 dict(id="d0122", song="output012.mp3", shots=[
  S("Una galassia intera viene verso di noi.", "c:d0122", ("ARRIVA", "una GALASSIA")),
  S("È Andromeda, e si avvicina a {quattrocentomila|400.000} chilometri orari.", "PIA04921", ("400000", "km/h verso di noi"), count=(0, 400000, "#"), z=(1.0, 1.25)),
  S("Per anni lo scontro sembrava sicuro.", "GSFC_20171208_Archive_e002059", ("LO SCONTRO", "sembrava sicuro")),
  S("Poi, nel {duemilaventicinque|2025}, i nuovi calcoli: {cinquanta|50} per cento. Testa o croce.", "GSFC_20171208_Archive_e002059", ("50", "testa o croce"), count=(100, 50, "#%"), z=(1.3, 1.6)),
  S("E anche se succede, le stelle quasi non si toccherebbero. Sono troppo lontane tra loro.", "GSFC_20171208_Archive_e001651", ("NESSUN", "botto"), z=(1.0, 1.3)),
  S("Hai miliardi di anni per pensarci. Testa o croce?", "c:d0122", ("TESTA", "o CROCE?"))]),
 # F: Mercurio +430/-180 C, niente atmosfera, ghiaccio nei crateri polari (MESSENGER, NASA)
 dict(id="d0123", song="output008.mp3", shots=[
  S("Qui ci sono {quattrocentotrenta|430} gradi. E c'è il ghiaccio.", "c:d0123", ("430 GRADI", "e c'è il GHIACCIO")),
  S("È Mercurio, il pianeta più vicino al Sole.", "PIA12371", ("MERCURIO", "il più vicino al Sole"), crop=(0, 0, .48, 1), fit=1.0),
  S("Di giorno è un forno. Di notte crolla a meno {centottanta|180}.", "GSFC_20171208_Archive_e001922", ("-180", "di notte"), count=(430, -180, "# GRADI"), col=(120, 225, 255)),
  S("Perché non c'è aria a tenere il calore.", "GSFC_20171208_Archive_e001922", ("ZERO ARIA", "niente coperta"), z=(1.5, 1.2), fy=.2),
  S("E il ghiaccio? È in fondo ai crateri dei poli, dove il Sole non arriva mai.", "c:d0123b", ("GHIACCIO", "dove è sempre notte")),
  S("Una scelta sola: {quattrocentotrenta|430} gradi, o meno {centottanta|180}?", "c:d0123", ("CALDO", "o FREDDO?"))]),
 # F: Urano: H2S nelle nuvole (Gemini 2018), asse 98 gradi, 42 anni di buio ai poli, Voyager 2 il 24/1/1986 unica sonda (NASA)
 dict(id="d0124", song="output012.mp3", shots=[
  S("Questo pianeta puzza di uova marce.", "c:d0124", ("UOVA MARCE", "un pianeta che PUZZA")),
  S("È Urano. Le sue nuvole contengono proprio quel gas.", "PIA18182", ("URANO", "stesso gas delle uova"), **GL),
  S("E non gira dritto: rotola su un fianco, come una palla.", "c:d0124b", ("ROTOLA", "su un fianco")),
  S("Così, ai poli, la notte dura {quarantadue|42} anni.", "PIA18182", ("42", "di buio"), count=(0, 42, "# ANNI"), fit=1.7, z=(1.0, 1.3)),
  S("Ci è passata una sola sonda: Voyager {due|2}, il {ventiquattro gennaio millenovecentottantasei|24 gennaio 1986}.", "PIA00346", ("24/1/1986", "Voyager 2"), fit=.9),
  S("Da allora non è più tornato nessuno.", "PIA18182", ("NESSUNO", "è più tornato"), **G2),
  S("Tu chi ci manderesti?", "c:d0124", ("CHI", "ci manderesti?"))]),
 # ---- TEST ANIMATI (cartone 3D, tutte le scene sono clip con personaggi) ----
 # F: luce del Sole 8 min 20 s; anche la gravita' viaggia alla velocita' della luce; superficie sotto zero in circa una settimana; vita chemiosintetica alle sorgenti idrotermali
 dict(id="a01", song="output005.mp3", shots=[
  S("E se il Sole sparisse, adesso?", "c:a01a", ("SENZA SOLE", "che succede?")),
  S("Per otto minuti, non te ne accorgeresti.", "c:a01b", ("8 MINUTI", "tutto normale")),
  S("Poi, buio. Di colpo.", "c:a01c", ("BUIO", "di colpo"), hit=True),
  S("In una settimana, la Terra finirebbe sotto zero.", "c:a01d", ("SOTTO ZERO", "in una settimana"), col=(120, 225, 255)),
  S("E senza la sua gravità, volerebbe via, dritta nello spazio.", "c:a01e", ("VIA!", "dritti nello spazio")),
  S("Qualcuno però ce la farebbe: i batteri, vicino ai vulcani in fondo al mare.", "c:a01f", ("I BATTERI", "ce la fanno")),
  S("Tu cosa faresti, in quegli otto minuti?", "c:a01g", ("E TU?", "cosa faresti?"))]),
 # F: Mercurio 47,4 km/s = ~170.500 km/h; Venere giorno 243 gg > anno 225; Giove ~2,5 volte la massa degli altri pianeti insieme; Urano inclinato 98 gradi; Plutone pianeta nano dal 2006 (NASA)
 dict(id="a02", song="output012.mp3", shots=[
  S("E se i pianeti fossero persone?", "c:a02a", ("I PIANETI", "se fossero persone")),
  S("Mercurio sarebbe quello sempre di corsa: {centosettantamila|170.000} chilometri orari.", "c:a02b", ("170000", "km/h: di corsa"), count=(0, 170000, "#")),
  S("Venere, la lunatica: il suo giorno dura più del suo anno.", "c:a02c", ("VENERE", "la lunatica")),
  S("Giove, il fratello maggiore: pesa più di tutti gli altri messi insieme.", "c:a02d", ("GIOVE", "il fratellone")),
  S("Saturno, la diva, con gli anelli sempre in mostra.", "c:a02e", ("SATURNO", "la diva")),
  S("Urano, il pigro: gira sdraiato.", "c:a02f", ("URANO", "il pigro")),
  S("E Plutone? Lo hanno cacciato dal gruppo nel {duemilasei|2006}.", "c:a02g", ("PLUTONE", "cacciato nel 2006")),
  S("Tu quale pianeta sei? Scrivilo qui sotto.", "c:a02a", ("E TU?", "quale sei?"))]),
]
