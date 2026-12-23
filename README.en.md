# Garden Plan for FreeGEOS

[Deutsch](README.md)

Garden and landscape planner for FreeGEOS (PC/GEOS). Garden Plan is the English
edition of *Gartenplan*. It contains the tools, menus and tool bars of GeoDraw
plus the **Garden** menu and the **Garden** bar.

![Program window](bilder/programm-en.png)

## Installation

Copy `GARDEN.GEO` from the folder `fertig` to the folder `WORLD` of your FreeGEOS
installation, and `SAMPLE_G.000` (the *Sample Garden*) to the folder `DOCUMENT`.
`GARDENEC.GEO` is the error-checking version for the EC system.

The English and the German edition can be installed side by side and open each
other's plans. Texts already on a plan keep their language; *Set up plan* and
*Update legend* write them again in the language of the program.

## Seven steps to a plan

1. **Line**: draw the plot boundary, ends snap. Or use *Insert by dimensions*.
2. **Fill**: click in the plot, it becomes lawn.
3. Draw the **building**; add patio, beds and pond as **areas** on top.
4. Draw **paths**, straight or curved, and put **gates** into the fence.
5. **Catalog**: place plants and equipment one by one or as a **row**.
6. Draw **sun and shadows**, **check boundary distances**.
7. **Set up plan** (sheet, title block, legend), then print.

Esc or a second click on the tool returns to the pointer.

## Garden bar

All functions are tools in nine groups. *Options → Customize Tool Bars* moves
each group to another bar or to the floating tool box; single tools can be
hidden. *Options → Save Options* keeps the arrangement.

| Group | Contents |
|---|---|
| Boundaries, gates, buildings | line, gate, building, pipe or cable, embankment |
| Areas and paths | rectangle, oval, freehand, polygon, fill, straight and curved path |
| Plants and equipment | single item, row |
| Label, dimension, height | name with m², dimension line, height mark |
| Catalog, by dimensions | catalog, insert by dimensions, line by dimensions, height and embankment |
| Title block, shadows, lists | set up plan, legend, sun, material list, boundary distances, rotate, centre |
| Kind of line, gate, building | 8 kinds of line, 4 kinds of gate and width, 8 kinds of building, 4 kinds of pipe or cable |
| Kind of area and path | 15 kinds of area; surface and width of paths |
| Spacing, scale, grid, defaults | plant spacing, scale 1:20 to 1:1000, grid, snap, defaults |

Choosing a kind also switches on the matching tool. The status line shows the
current choice in square brackets and the dimensions while you drag.

## Features

- **Catalog**: 114 items in 9 groups, 67 of them plants with notes on height,
  site, flowering or harvest. Width, depth and rotation can be changed.
- **Fill** finds the area enclosed by lines, also with slanted boundaries.
- **Sun and shadows**: shadows of buildings, trees, hedges and walls for day 21 of
  a month, by time, latitude and north direction.
- **Plant and material list**: square metres, lengths, numbers of items and
  approximate amounts of seed, plants and bulk material.
- **Check boundary distances**: reports trees, shrubs and hedges that are too
  close to the line *Plot boundary*.

**Good to know**

- **Boundary distances depend on where you live.** The default values (0.50 m up
  to 2 m high, 2.00 m above) follow the law of Saxony, Germany. Enter your local
  values in the *Report* window.
- Times are Central European Time, with summer time from April to October, and are
  exact for 15° east. In other time zones convert the time first.
- Shadows assume level ground, box-shaped buildings and the usual heights from
  the catalog. The latitude is north of the equator.
- Flowering and harvest times apply to Central Europe.
- A label shows the whole area. List and legend deduct what lies completely on it
  (house, patio, bed). With partial overlap this is an approximation.
- Shadows, legend and dimensions do not follow changes by themselves: draw them
  again or choose *Update legend*.
- To fill an area, lines must meet at their ends; crossing is not enough.
- Rotating, centring, setting up and converting cannot be undone with *Undo*.
- To print on A3, choose the paper size "A3" under *Options* in the print dialog.
- Dimensions are metric, dates are suggested as year-month-day.

## Building

The English source is generated from the German one; all texts are in
`englisch/texte.txt`:

```
python3 tools/make_englisch.py
cp -r GardenPlan $LOCAL_ROOT/Appl/GardenPlan
cd $LOCAL_ROOT/Appl/GardenPlan
mkmf && pmake depend
pmake garden.geo gardenec.geo
```

---

2026 © Johannes Möller, Syhra · Apache-2.0
