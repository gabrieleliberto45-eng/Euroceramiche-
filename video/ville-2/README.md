# Quattro ville, quattro reel

| scena | piastrella | ambienti |
|---|---|---|
| `mare.py` | Onix Gold, lucido | portico ad archi → salone sul mare → cucina con isola |
| `notte.py` | Diamond Dark Blue, lucido | drone sulle piscine → porta a bilico → corridoio → bagno |
| `chalet.py` | V Miele, **opaco**, spina francese (non ruotare) | neve → soggiorno con camino → camera |
| `giardino.py` | Diamond Smeraldo, lucido | fontana → porte ad arco → atrio → sala da pranzo |

1. `python3 mare.py` costruisce `mare.blend` (modelli e HDRI Poly Haven CC0 in `../ph`, vedi `../villa-black-gold/dl.py`).
2. `TS=0,3,8 W=360 SPP=6 python3 render.py mare` prova dei fotogrammi; `python3 sheet.py mare` li affianca.
3. `./loop.sh mare notte chalet giardino` rendering completo, riprende da dove si era fermato (due processi per scena, circa 4,5 GB l'uno).
4. `python3 music.py mare` musica originale; `./finish.sh mare Nome` titoli, colore, MP4 in alta qualità e versione leggera.
5. `still.py web.json 1 16` immagini fisse usate nel sito.

Le texture in `tiles/` sono ingrandite con AI dalle immagini del catalogo: vanno sostituite con gli originali appena disponibili. `art.jpg` è il quadro dello chalet.
