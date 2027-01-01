# Benelux Add-on for GETS

Dutch, Belgian and Luxembourg trains for OpenTTD, in the style and scale of [GETS](https://github.com/GarlicBread42/GETS) (German Extrazoom Trainset).

![All trains](docs/overview.png)

## What is this?

An Extrazoom NewGRF for [OpenTTD](https://www.openttd.org): 77 variants of 48 trains, from the NS 3700 of 1910 to the CFL 2450 of 2026. The sprites are 32bpp at 4x zoom, rendered from voxel models with Timberwolf's GoRender, just like GETS.

- Multiple units have a fixed length. Steam engines have moving rods. Mat '64 sounds its horn when it departs.
- Speed, power and weight are those of the real trains.
- Prices, running costs, tractive effort of multiple units and lifespan are balanced against comparable GETS trains.
- Purchase and running costs automatically follow the cost settings of GETS.

![In the game](docs/ingame.png)

## Requirements

- OpenTTD 13.0 or newer. Tested with 16.0.
- GETS is recommended: it provides the coaches and wagons. Without GETS the set works with its default costs. Tested with GETS 0.6 and 0.7.

## Installation

Download `benelux_gets.grf` from the [releases](https://github.com/Kl0t3/GETS-Benelux/releases), put it in the `newgrf` folder of OpenTTD and add it in *NewGRF settings*. On a multiplayer server, the server and all players need exactly the same file.

## Trains

| Year | Train | Type | km/h | hp | Seats |
|---|---|---|---|---|---|
| 1910 | NS 3700 "Jumbo" | steam | 110 | 1,350 | – |
| 1919 | NMBS/SNCB Type 64 (Prussian livery) | steam | 100 | 1,180 | – |
| 1919 | NMBS/SNCB Type 81 (Prussian livery) | steam | 55 | 1,260 | – |
| 1924 | NS Mat '24 "Blokkendoos" (3 cars) | electric unit | 100 | 1,775 | 200 |
| 1925 | NMBS/SNCB Type 64 | steam | 100 | 1,180 | – |
| 1925 | NMBS/SNCB Type 81 | steam | 55 | 1,260 | – |
| 1930 | NS 6300 | steam | 90 | 1,600 | – |
| 1934 | NS Mat '34 DE3 (3 cars) | diesel unit | 125 | 820 | 160 |
| 1935 | NMBS/SNCB AM35 (4 cars) | electric unit | 120 | 1,298 | 353 |
| 1936 | NS Mat '36 (3 cars) | electric unit | 125 | 1,776 | 192 |
| 1939 | NMBS/SNCB Type 12 | steam | 140 | 2,500 | – |
| 1948 | CFL 5500 | steam | 80 | 1,777 | – |
| 1951 | NS 1200 | electric | 130 | 2,977 | – |
| 1951 | CFL 150 "Uerdingen" (railbus) | diesel unit | 90 | 108 | 47 |
| 1953 | NS DE2 "Blauwe Engel" (2 cars) | diesel unit | 120 | 450 | 133 |
| 1954 | NMBS/SNCB 22 | electric | 130 | 2,333 | – |
| 1954 | NMBS/SNCB AM54 (2 cars, green) | electric unit | 130 | 986 | 171 |
| 1955 | NS 2200 | diesel | 100 | 900 | – |
| 1955 | NMBS/SNCB 43 (railcar, green) | diesel unit | 90 | 394 | 99 |
| 1955 | NMBS/SNCB 52 | diesel | 120 | 1,696 | – |
| 1955 | CFL 1600 | diesel | 120 | 1,696 | – |
| 1956 | NS Mat '54 "Hondekop" (4 cars) | electric unit | 140 | 1,824 | 280 |
| 1956 | NMBS/SNCB AM56 (2 cars, stainless steel) | electric unit | 130 | 986 | 171 |
| 1958 | CFL 3600 | electric | 120 | 3,554 | – |
| 1961 | NMBS/SNCB 55 | diesel | 120 | 1,924 | – |
| 1962 | NMBS/SNCB AM62 (2 cars, green) | electric unit | 130 | 999 | 180 |
| 1963 | CFL 1800 | diesel | 120 | 1,924 | – |
| 1964 | NS Mat '64 Plan T (4 cars, green) | electric unit | 140 | 1,877 | 299 |
| 1966 | NS Mat '64 Plan V (2 cars, green) | electric unit | 140 | 681 | 143 |
| 1968 | NS Mat '64 Plan V (2 cars) | electric unit | 140 | 681 | 143 |
| 1968 | NS Mat '64 Plan T (4 cars) | electric unit | 140 | 1,877 | 299 |
| 1972 | NMBS/SNCB 43 (railcar, red and yellow) | diesel unit | 90 | 394 | 99 |
| 1975 | NS SGM "Sprinter" (2 cars) | electric unit | 125 | 1,740 | 144 |
| 1975 | NMBS/SNCB AM75 (4 cars, orange) | electric unit | 140 | 1,849 | 358 |
| 1981 | NS 1600 | electric | 180 | 6,088 | – |
| 1981 | NMBS/SNCB AM80 "Break" (2 cars) | electric unit | 160 | 1,903 | 171 |
| 1983 | NS ICM "Koploper" (3 cars) | electric unit | 160 | 1,690 | 226 |
| 1983 | NS SGM "Sprinter" (3 cars) | electric unit | 125 | 1,740 | 224 |
| 1985 | NMBS/SNCB AM66 (2 cars, red) | electric unit | 140 | 1,047 | 180 |
| 1985 | NMBS/SNCB AM75 (4 cars, red) | electric unit | 140 | 1,849 | 358 |
| 1988 | NS 6400 | diesel | 120 | 1,582 | – |
| 1988 | NMBS/SNCB AM86 (2 cars) | electric unit | 120 | 1,047 | 177 |
| 1990 | NS ICM "Koploper" (4 cars) | electric unit | 160 | 2,535 | 301 |
| 1992 | NMBS/SNCB AM80 "Break" (3 cars) | electric unit | 160 | 1,903 | 254 |
| 1994 | NS VIRM (4 cars) | electric unit | 160 | 2,135 | 391 |
| 1996 | NMBS/SNCB AM96 (3 cars) | electric unit | 160 | 1,903 | 212 |
| 1999 | NMBS/SNCB 77 | diesel | 100 | 1,542 | – |
| 2000 | NMBS/SNCB AM73 (2 cars, modernised) | electric unit | 140 | 1,047 | 180 |
| 2001 | NS VIRM (6 cars) | electric unit | 160 | 3,202 | 571 |
| 2001 | NMBS/SNCB MW41 (2 cars) | diesel unit | 120 | 1,319 | 150 |
| 2003 | NS SGMm "Sprinter" (3 cars, modernised) | electric unit | 125 | 1,740 | 164 |
| 2004 | CFL 4000 "Traxx" | electric | 140 | 7,510 | – |
| 2007 | NMBS/SNCB 28 "Traxx" | electric | 140 | 7,510 | – |
| 2007 | NS ICMm "Koploper" (3 cars, modernised) | electric unit | 160 | 1,690 | 255 |
| 2007 | NS SGMm "Sprinter" (2 cars, modernised) | electric unit | 125 | 1,740 | 104 |
| 2009 | NS SLT "Sprinter" (4 cars) | electric unit | 160 | 2,012 | 216 |
| 2009 | NS SLT "Sprinter" (6 cars) | electric unit | 160 | 2,682 | 342 |
| 2009 | NMBS/SNCB AM80M "Break" (3 cars, modernised) | electric unit | 160 | 1,903 | 248 |
| 2010 | NS ICMm "Koploper" (4 cars, modernised) | electric unit | 160 | 2,535 | 340 |
| 2012 | NMBS/SNCB AM08 "Desiro ML" (3 cars) | electric unit | 160 | 2,950 | 280 |
| 2012 | NMBS/SNCB AM86M (2 cars, modernised) | electric unit | 120 | 1,047 | 177 |
| 2014 | CFL 2300 "KISS" (3 cars) | electric unit | 160 | 4,023 | 284 |
| 2015 | NMBS/SNCB AM75M (4 cars, modernised) | electric unit | 140 | 1,849 | 368 |
| 2016 | NS FLIRT (3 cars) | electric unit | 160 | 3,419 | 158 |
| 2016 | NS FLIRT (4 cars) | electric unit | 160 | 4,023 | 214 |
| 2018 | NS SNG "Civity" (3 cars) | electric unit | 160 | 2,146 | 148 |
| 2018 | NS SNG "Civity" (4 cars) | electric unit | 160 | 3,218 | 200 |
| 2021 | NS VIRMm (4 cars, new livery) | electric unit | 160 | 2,135 | 391 |
| 2021 | NS VIRMm (6 cars, new livery) | electric unit | 160 | 3,202 | 571 |
| 2021 | NMBS/SNCB M7 (4 cars) | electric unit | 200 | 4,023 | 425 |
| 2021 | NMBS/SNCB M7 (6 cars) | electric unit | 200 | 4,023 | 698 |
| 2023 | NS ICNG (5 cars) | electric unit | 200 | 3,413 | 258 |
| 2023 | NS ICNG (8 cars) | electric unit | 200 | 4,546 | 417 |
| 2024 | NS ICNG (5 cars, new livery) | electric unit | 200 | 3,413 | 258 |
| 2024 | NS ICNG (8 cars, new livery) | electric unit | 200 | 4,546 | 417 |
| 2024 | CFL 2400 "Coradia" (3 cars) | electric unit | 160 | 4,425 | 334 |
| 2026 | CFL 2450 "Coradia" (6 cars) | electric unit | 160 | 8,515 | 692 |

There is a picture of every train in [docs/trains](docs/trains).

## How to build from source

You need Python and [NML](https://github.com/OpenTTD/nml) (`pip install nml`). All sprites are included, so this is enough:

```
python build.py
```

This writes the grf and a package for BaNaNaS to `build/`.

To change the models you also need `numpy`, `pillow` and [GoRender](https://github.com/mattkimber/gorender) 1.4.0. The models are made by Python scripts in `src` (comments are in Dutch). Set `GORENDER` to the path of `renderobject` and run in `src`:

```
python bouw.py sprites <name>    # names are listed under SETS in bouw.py
python bouw.py koop              # purchase list sprites
python bouw.py nml               # writes benelux.nml and the language file
```

| Folder | Contents |
|---|---|
| `Voxels` | The models as MagicaVoxel files (first animation frame) |
| `gfx`, `sfx`, `lang`, `benelux.nml` | Input for the NML compiler |
| `src` | Scripts that make the models, sprites and NML |
| `src/gets_voxels` | GETS models that parts of this set are based on |
| `src/brets` | Render settings and palette of BRETS |
| `src/kosten.py`, `src/economie.json` | How each train is balanced against GETS |

The scale and palette of the models are described in [SCALE.md](SCALE.md).

## Accuracy

The models follow dimensioned drawings, published data and photographs. Main sources: loco-info.com, belrail.be, rail.lu, spoorgroepluxemburg.nl, railwiki.nl (ICM, VIRM with the NS general plan, ICNG, SNG, SLT and SGM, and the NS drawings of Mat '24, '34, '36, '54, '64 and DE2), Stadler (NS FLIRT), SNCB (AM08), CFL (2300), mmfl58.be (technical sheets and photographs of the Belgian multiple units, railcars, SNCB 52 and M7), kusee.nl (CFL 150 and 1600), pfttsp.be (SNCB 43), the side views by MLG in the HyperRail app (positions of doors and windows, measured only), the-blueprints.com, nicospilt.com, Wikipedia, Wikimedia Commons (with photographs of Het Utrechts Archief and SNCB), and the introduction of *Stoomlocomotieven types 60, 62, 64 en 81 van de NMBS* (Delie, Moulin and Van Ussel).

Some values are estimates because no source was found:

- Mat '24: speed, weight and seats. SGM and SGMm: positions of doors and windows, calculated from photographs. Weight of the 2-car AM80. The years in which the AM66 and AM75 became red (1985 is used). Weight of SNCB type 12 with tender. Power of NS 6400. Seats of the ICMm and the VIRMm.
- Bogie positions of NS 1200 and NS 2200, the green livery of SNCB 22, and the position of the cab on NS 6400.
- SNCB 43: the year in which it became red and yellow (1972 is used), and both ends are drawn alike. CFL 2450: the window layout of the double-deck middle cars. CFL 2400 and 2450: positions of doors and windows, calculated from photographs, and part of the roof equipment.
- The year in which SNCB types 64 and 81 became green (1925 is used).

Where sources disagree: AM54 and AM56 have 171 seats (mmfl58.be; Wikipedia gives 185), the CFL 150 runs 90 km/h (kusee.nl; rail.lu gives 105), and the M7 runs 200 km/h (mmfl58.be; one source gives 160 for the 6-car train). Weights are those of the empty train.

Corrections are welcome, please open an issue.

## Licensing and thanks

This set is licensed under the [GPL v2](LICENSE), like GETS and BRETS. The models and scripts were made with the help of AI.

Thanks to:

- **GarlicBread42** and the GETS contributors. SNCB type 64, SNCB 28 and CFL 4000 are repainted and adapted GETS models. The NS 1600 uses GETS bogies and pantographs, and several multiple units, such as the SNCB AM08 and the CFL 2300, use GETS bogies and roof equipment.
- **Timberwolf** (Matt Kimber) for [GoRender](https://github.com/mattkimber/gorender).
- **Su1phur** and the [BRETS](https://github.com/BRTrains/BRTrains2-Extended) contributors for the render settings and palette, and for feedback on the models.
- **[Dylan's Depot](https://www.youtube.com/@Dylans-Depot)** for the horn of the Mat '64, taken from [this video](https://www.youtube.com/watch?v=PMd-U9cct3U) and used with [permission](permissions/README.md#horn-of-the-mat-64).

This is a fan project. It is not connected to NS, NMBS/SNCB or CFL.
