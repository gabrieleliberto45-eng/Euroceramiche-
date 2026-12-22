# Decisioni sul sistema di design (rispetto a MASTER.md)

MASTER.md è l'output grezzo della skill UI/UX Pro Max. Sul sito valgono queste scelte
(ridisegno di dicembre 2026, dettagli in `PRODUCT.md`):

- **Colori**: non adottati quelli di MASTER.md. La palette viene dai materiali venduti: verde
  Alpi, Calacatta, travertino, ottone, salvia (variabili in testa a `assets/css/site.css`).
- **Tipografia**: Marcellus (titoli) e Hanken Grotesk (testi) al posto di Cinzel / Josefin Sans.
- **Forma**: esagono e cubo del marchio al posto dei riquadri; angoli dei pulsanti appena smussati.
- **Motion**: scene legate allo scroll in canvas 2D, senza librerie; ferme con prefers-reduced-motion.
- **Regole UX applicate**: etichette visibili e validazione all'uscita dal campo; target touch
  ≥ 44 px; header fisso con scroll-padding; velo scuro sotto i testi sopra le foto.
