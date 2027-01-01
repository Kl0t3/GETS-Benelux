# Scale and palette

The models follow the scale and palette of GETS, not those of BRETS. From BRETS only the render settings (`src/brets/manifest.json`) and the palette file for GoRender are used.

## Length

One voxel is about 10 cm. A vehicle is made of three articulated parts (tenders and most tender engines: one), and the sprite is on the middle one. The parts together must match the length of the model:

| Parts | Units | Voxels | Real length | Used for |
|---|---|---|---|---|
| 4,7,4 | 15 | 246 | 26 m and more | long coaches: VIRM, ICM, SGM, end cars of Mat '64, AM08, AM86, AM96, CFL 2300, 2400 and 2450, M7 (except the motor car), like the GETS n-Wagen, Dosto, BR 445 and ET 30 |
| 4,6,4 | 14 | 230 | 22 to 26 m | Mat '36, Mat '54, DE2, middle cars of Mat '64, AM35, AM54, AM62, AM75, AM80, MW41, SNCB 43, motor car of the M7, end cars of the FLIRT, like the GETS VT 137 and ET 31 |
| 4,5,4 | 13 | 214 | 21.4 m | Mat '34, end cars of the SNG, ICNG cars next to the split in the middle |
| 4,4,4 | 12 | 198 | 19.8 m | Mat '24, Traxx, end cars of the SLT |
| 4,3,4 | 11 | 180 | 18.0 m | NS 1200, NS 1600, SNCB 22, SNCB 52, CFL 1600, middle cars of the FLIRT, ICNG cars with two Jacobs bogies (184 voxels, so that the bogies join up) |
| 4,2,4 | 10 | 164 | 16.4 m | SNCB 77, NS 6300, middle cars of the SNG (168 voxels) and the SLT (166 voxels), so that the bogies join up |
| 3,3,3 | 9 | 148 | 14.8 m | NS 2200, NS 6400, CFL 3600 |
| 6 | 6 | 98 | 9.8 m | CFL 150 (one part, two axles) |

Long coaches are shortened a little, as in GETS: 26.4 m becomes 246 voxels. Cars of 246 voxels that were modelled at 230 get 16 extra columns in flat places between the windows (`src/rek.py`); noses, doors and bogies keep their shape. Parts that differ from the rest of the train are listed in `BAKLEN` in `src/bouw.py`.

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
