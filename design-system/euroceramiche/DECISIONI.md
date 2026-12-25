# Decisioni sul sistema di design (rispetto a MASTER.md)

MASTER.md è l'output grezzo della skill UI/UX Pro Max. Sul sito valgono queste scelte
(ridisegno di dicembre 2026, dettagli in `PRODUCT.md`):

- **Colori**: non adottati quelli di MASTER.md. La palette viene dai materiali venduti: blu
  maiolica, Calacatta, travertino, ottone, nebbia (variabili in testa a `assets/css/site.css`).
- **Tipografia**: Marcellus (titoli) e Hanken Grotesk (testi) al posto di Cinzel / Josefin Sans.
- **Forma**: esagono e cubo del marchio al posto dei riquadri; angoli dei pulsanti appena smussati.
- **Motion**: scene legate allo scroll in canvas 2D, senza librerie; ferme con prefers-reduced-motion.
- **Regole UX applicate**: etichette visibili e validazione all'uscita dal campo; target touch
  ≥ 44 px; header fisso con scroll-padding; velo scuro sotto i testi sopra le foto.

## Home come viaggio in 3D (dicembre 2026)

- Richiesta: sito tutto in 3D, un percorso da vivere che racconti il lavoro per immagini, con uno slow motion molto fluido.
- Una sola scena WebGL dietro alla pagina, dodici tempi, telecamera a fotogrammi chiave interpolati senza strappi.
- Il paese è al crepuscolo: i testi chiari restano leggibili e il blu e l'ottone continuano la palette.
- Il lavabo è scuro perché l'acqua si vede solo contro uno sfondo scuro.
- Sul telefono il soggetto si centra nello spazio libero sopra il testo, misurato capitolo per capitolo.
- Le foto dello showroom sono provvisorie (Pexels): quando arrivano quelle vere basta sostituire `faccia-*.webp`.

## Dal verde al blu
- Il verde non è piaciuto al cliente: non va reintrodotto. Al suo posto il blu maiolica, colore della ceramica siciliana.
- `tools/3d/src/sguardo.js` aggiunge bagliore dell'oro, raggi, sfocato e vignettatura. Si spegne da solo se il telefono fatica.
- L'oro è la luce del racconto: fughe del cubo, tratti del progetto, piastrelle appena arrivate, luminarie del paese.
