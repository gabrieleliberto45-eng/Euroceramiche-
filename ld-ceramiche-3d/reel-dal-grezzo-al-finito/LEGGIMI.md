# Reel LD Ceramiche "dal grezzo al finito"

Tre reel verticali (1080x1920, 30 fps, 15 s) a camera fissa: una stanza al grezzo si costruisce pezzo per pezzo.

| File | Ambiente | Superfici |
|---|---|---|
| `ld-reel-smeraldo.mp4` | bagno con doccia | Diamond Smeraldo, Nero Marquinia |
| `ld-reel-blu.mp4` | salotto con camino | Diamond Dark Blue, Onice Beige |
| `ld-reel-vasca.mp4` | bagno con vasca | Onice Brown, V Miele |

Le stanze sono ricostruzioni 3D, non foto di lavori eseguiti.

## Come si rifanno
1. `smeraldo.py`, `blu.py`, `vasca.py`: scene in Blender/Cycles. Producono i fotogrammi fermi (`s*`) e quelli in movimento (`m_*`). `base.py` contiene le parti comuni e usa le librerie della cartella `../sorgenti`.
2. `piani.py`: la scaletta. Cambiando i tempi qui si spostano insieme immagini e suoni.
3. `suono.py`: un suono sintetizzato per ogni materiale e una musica originale. `ascolta.py` controlla che ogni colpo si senta anche dall'altoparlante di un telefono.
4. `comp.py` monta i fotogrammi, `monta.sh <nome>` produce il video.
