# Scale and palette

The models follow the scale and palette of GETS, not those of BRETS. From BRETS only the render settings (`src/brets/manifest.json`) and the palette file for GoRender are used.

## Length

One voxel is about 10 cm. A vehicle is made of three articulated parts (tenders and most tender engines: one), and the sprite is on the middle one. The parts together must match the length of the model:

| Parts | Units | Voxels | Real length | Used for |
|---|---|---|---|---|
| 4,7,4 | 15 | 246 | | middle car of the AM08 (GETS model) |
| 4,6,4 | 14 | 230 | 23 m and more | long coaches, also those of 26 m |
| 4,5,4 | 13 | 214 | 21.4 m | Mat '34, ICNG cars next to the split in the middle |
| 4,4,4 | 12 | 198 | 19.8 m | SNG, Traxx |
| 4,3,4 | 11 | 180 | 18.0 m | NS 1200, NS 1600, SNCB 22, ICNG cars with two Jacobs bogies (184 voxels, so that the bogies join up) |
| 4,2,4 | 10 | 164 | 16.4 m | SNCB 77, NS 6300 |
| 3,3,3 | 9 | 148 | 14.8 m | NS 2200, NS 6400, CFL 3600 |

Long coaches are shortened to 230 voxels, as in GETS. Parts that differ from the rest of the train are listed in `BAKLEN` in `src/bouw.py`.

## Width and height

- Model space: 42 wide, 67 high (`Model` in `src/gv.py`).
- Single-deck body: about 48 high. Double-deck body: about 60 high.
- Raised pantograph: up to 67 high.
- The limits of BRETS (40 wide, 48 high) do not apply.

## Palette

`src/voxuit.py` writes every model with the palette of the GETS model `BR_4110_front.vox` and replaces each colour by the nearest one in it. Palette number in the `.vox` file = OpenTTD colour + 2. Own models do not use:

- the company colours (80-87 and 198-205);
- the animated colours and pink (215 and higher).

Voxels taken unchanged from GETS keep their own palette number.
