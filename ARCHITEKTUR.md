# Architektur – Gartenplan für FreeGEOS

Ein Modul `Gartenplan/garten.goc` (Typen, Klassen, globaler Zustand,
Programm- und Dokumentobjekte) mit den eingebundenen `.goh`-Dateien je
Aufgabe: `gdraw`/`gplan` (Oberfläche GeoDraw bzw. Menü und Leiste
„Garten“), `gbar` (Werkzeuggruppen), `gdoc` (Dokument, Lineale,
Drucken), `gmath` (Millimeter ↔ Punkte, Zahlen als Text), `gobj`
(Zeichenobjekte erzeugen und wiederfinden), `gsym` (Katalog der
Pflanzen und Ausstattung), `garea` (Flächen, Gebäude, Füllen),
`gframe` (Plankopf und Legende), `gliste` (Materialliste und
Grenzabstände), `gsonne` (Sonne und Schatten), `gtool` (Werkzeuge:
Maus, Fangen, Vorschau), `gcmd` (Befehle aus Menü, Leiste und
Dialogen), `gicon`/`glogo` (Symbole und Logo).

Das Zeichenblatt ist ein GrObjBody der GrObj-Bibliothek; alle Teile
sind gewöhnliche Zeichenobjekte. Eine Marke im Linienattribut
(`MARK_…`, Gehrungsgrenze) sagt, was ein Objekt ist; Lage und Größe
werden bei Bedarf frisch vom Blatt gelesen. Gerechnet wird in ganzen
Millimetern, auf dem Blatt in Punkten mit 16 Bit Nachkomma. Der Kopf
von `garten.goc` erklärt den Ablauf.

## Glossar sprechende Namen 1.0.1

Regel wie beim Küchenplaner 1.0.1 (Johannes, 27.12.2026: kryptische
Namen umbenennen, Verhalten unverändert). Das Planer-Engine-Glossar
des Küchenplaners ist hier übertragen:

1. **Typen und Felder sagen, was sie enthalten**
   (`Wall{kind,start,end,direction,length,thickness}`,
   `CatalogPiece{category,widthCm,depthCm,heightDm,elements}`,
   `PlanElement{kind,x1,y1,x2,y2,fill}`).
2. **Lokale Namen sagen ihre Rolle** (`object`, `center`, `direction`,
   `textEnd`, `listBlockHandle`, `bodyInstance`, `pageSizeReport`).
   Kurzes `i`/`j`/`x`/`y` in engen Schleifen und Koordinaten
   (`FixedPoint.x/y`, `PlanElement.x1…y2`) darf bleiben. `psr` in der
   Methode `MSG_PRINT_REPORT_PAGE_SIZE` ist der von der Oberfläche
   vorgegebene Parametername und bleibt.
3. **Nicht anfassen:** Ressourcen-/Token-Namen (`GART`, `GARD`,
   Hersteller-ID 16506), UI-Objektnamen, sichtbare Texte außer der
   Versionsnummer, gespeicherte Dokumentdaten (Markenwerte,
   Katalognummern, Instanzvariablen `GBI_…`). String-Literale bleiben
   bytegleich (geprüft, einzige Änderung „Version 1.0.1“).
4. **Kommentare mit umbenennen**, wo sie alte Namen nennen.
5. **Beweis:** Menübuchstaben-Test grün, DE/EN/EC 0
   Compiler-Warnungen, Basebox Alt-Dokument/Kernfunktionen/Info/F1,
   Johannes-Retest vor Upload.

| Bereich | alt → neu |
|---|---|
| Typen | `FPt` → `FixedPoint`, `SymEl/SymDef` → `PlanElement/CatalogPiece`, `syms/eName` → `catalogPieces/elementsName` |
| Wand | `Wall{a,b,u,len,th}` → `Wall{start,end,direction,length,thickness}` |
| Zustand | `gBody/gDoc/gScale` → `activeBody/activeDocument/activeScale`, `curTool/toolBusy` → `currentTool/toolSwitching`, `opts` → `planOptions`, `undoLast` → `undoLastObject`, `nWalls/nPoly` → `wallCount/polygonPointCount`, `lastEnd/haveLast` → `lastWallEnd/haveLastWallEnd` |
| Vorgaben | `gateMm/pathMm` → `gateWidthMm/pathWidthMm`, `snapMm/gridMm` → `snapGridMm/visibleGridMm`, `symCat/symId/symW/symH/symRot` → `chosenCategory/chosenSymbolId/chosenWidthCm/chosenDepthCm/chosenRotation`, `lineKind/gateKind/…` → `chosenLineKind/chosenGateKind/…` |
| Zug/Vorschau | `p0/p1` → `dragStart/dragEnd`, `dragging` → `mouseDragging`, `ghost/nGhost/ghostOn` → `ghostLines/ghostLineCount/ghostVisible`, `hitWall/hitPos` → `openingWallIndex/openingPosition`, `symPos/symAngle` → `symbolPosition/symbolAngle` |
| Konstanten | `T_…` → `TOOL_…` (`T_DIM` → `TOOL_DIMENSION`), `OP_…` → `OPTION_…`, `DK_…` → `DOOR_…_GATE`, `C_…` → `COLOR_…` (`C_WHT/C_BLK/C_YEL` → `COLOR_WHITE/COLOR_BLACK_PLAN/COLOR_YELLOW`), `AK_/BK_/LK_/WK_` → `AREA_KIND_/BAR_KIND_/LINE_KIND_/WALL_KIND_`, `FO_/FR_/TX_/ND_/RF_/LG_/LY_/LB_` → `FRAME_OPTION_/FRAME_/TEXTURE_/NEED_/ROOF_/LEGEND_/LAYER_/LABEL_`, `E_…` → `ELEMENT_…`, `DEF_…` → `DEFAULT_…`, `MAXWALL/MAXPOLY/MAXGHOST` → `WALL_MAX/POLYGON_POINT_MAX/GHOST_LINE_MAX`, `NSYM` → `CATALOG_COUNT` |
| Rechnen/Text | `AbsW` → `AbsoluteFixed`, `Hypot` → `VectorLength`, `Dot` → `DotProduct`, `Along` → `PointAlong`, `PutS/PutN/PutM/PutM2/PutField` → `AppendText/AppendNumber/AppendMeters/AppendSquareMeters/AppendListField`, `WW(…)` → `FixedAsDWord(…)`, `UN(…)` → `UnitsFromFixed(…)`, `RND` → `RoundToPoint` |
| Objekte/Dokument | `GetMap/SetMap` → `ReadMapBlock/WriteMapBlock`, `DocObj` → `DocumentObject`, `SetBounds` → `ApplySheetBounds`, `rgb` → `colorRgbTable`, `areaTab/houseTab/lineTab/pipeTab` → `areaKindTable/houseKindTable/lineKindTable/pipeKindTable` |
| Werkzeuge/Befehle | `Status/StatusHint/Tell` → `SetStatusText/ShowToolHint/ShowMessage`, `Direction` → `DirectionAndLength`, `WallBox/AddLeaf` → `AddWallBox/AddGateLeaf`, `ShowMove` → `ShowDragPreview`, `Finish` → `FinishDrag`, `Begin/End` → `BeginDrag/EndDrag`, `CatStart` → `CategoryStart`, `BuildList` → `BuildPartsList` |
| Lokale Rollen | `o/obj` → `object`, `p` → `point`/`textEnd`, `c` → `center`/`colorIndex`, `u/v` → `direction`/`perpendicular`, `w/h` → `width`/`height` bzw. `wall`, `mh/bi/psr/la/aa/au/gi/bh` → `listBlockHandle/bodyInstance/pageSizeReport/lineAttr/areaAttr/undoAction/grObjData/bodyHandle`, `buf/txt` → `textBuffer/labelText`, `len/pos/ang/dir/dist` → `length/positionAlong/angle/directionIndex/signedDistance` |
| Garten-eigen | `pts/seed` → `polygonPoints/textureSeed`, `nest/used/areaN/…` → `nestedAreas/catalogUsedCounts/areaCounts/…`, `sunUp/shMid/nHull` → `sunUpComponent/shadowOrigin/hullPointCount`, Element-Makros `R/H/O/E/W/B/N/L/X/END` → `ELEMENT_RECT_AT/…/ELEMENT_END_MARK` |

Umfang 1.0.1: rund 9.400 umbenannte Stellen (Engine-Globale und
-Felder, Garten-Globale und -Felder sowie lokale Namen in etwa
140 Funktionen/Methoden), keine Verhaltensänderung.
