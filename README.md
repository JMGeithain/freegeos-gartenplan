# Gartenplan für FreeGEOS

[English](README.en.md)

Garten- und Landschaftsplaner für FreeGEOS (PC/GEOS). Gartenplan enthält die
Werkzeuge, Menüs und Leisten von GeoDraw und dazu das Menü und die Leiste
**Garten**.

![Beispielgarten](bilder/plan.png)

[Programmfenster](bilder/programm.png) · [Katalog](bilder/katalog.png) ·
[Menü Garten](bilder/menue.png) · [Materialliste](bilder/liste.png) ·
[Symbole](icon/vorschau.png) · [Beispielgarten als PDF](fertig/Beispielgarten.pdf)

## Installation

`GARTEN.GEO` aus dem Ordner `fertig` in den Ordner `WORLD` der
FreeGEOS-Installation kopieren, `BEISPIEL.000` (den *Beispielgarten*) in den
Ordner `DOCUMENT`. `GARTENEC.GEO` ist die Fehlerprüf-Version für das EC-System.

Die englische Ausgabe *Garden Plan* ist `GARDEN.GEO` (EC: `GARDENEC.GEO`) mit dem
*Sample Garden* `SAMPLE_G.000`. Beide Ausgaben vertragen sich nebeneinander und
öffnen gegenseitig ihre Pläne.

## In sieben Schritten zum Plan

1. **Linie**: Grundstücksgrenze ziehen, Enden rasten ein. Oder *Nach Maß*.
2. **Füllen**: in das Grundstück klicken, es wird Rasen.
3. **Gebäude** aufziehen; Terrasse, Beete und Teich als **Flächen** darauf.
4. **Wege** gerade oder geschwungen ziehen, **Tore** in den Zaun setzen.
5. **Katalog**: Pflanzen und Ausstattung einzeln oder als **Reihe** setzen.
6. **Sonne und Schatten** zeichnen, **Grenzabstände** prüfen.
7. **Plan einrichten** (Blatt, Plankopf, Legende), dann drucken.

Esc oder ein zweiter Klick auf das Werkzeug führt zum Zeiger zurück.

## Leiste Garten

Alle eigenen Funktionen sind Werkzeuge in neun Gruppen. *Optionen →
Werkzeugleisten einrichten* legt jede Gruppe in eine andere Leiste oder in den
schwebenden Werkzeugkasten; einzelne Werkzeuge lassen sich ausblenden.
*Optionen → Einstellungen sichern* merkt sich die Anordnung.

| Gruppe | Inhalt |
|---|---|
| Grenzen, Tore, Gebäude | Linie, Tor, Gebäude, Leitung, Böschung |
| Flächen und Wege | Rechteck, Oval, Freihand, Vieleck, Füllen, gerader und geschwungener Weg |
| Pflanzen und Ausstattung | einzeln, Reihe |
| Beschriften, Maß, Höhe | Name mit m², Maßlinie, Höhenpunkt |
| Katalog, Nach Maß | Katalog, Nach Maß, Linie nach Maß, Höhe und Böschung |
| Plankopf, Schatten, Listen | Plan einrichten, Legende, Sonne, Materialliste, Grenzabstände, Drehen, Zentrieren |
| Auswahl: Linien, Tore, Gebäude | 8 Linienarten, 4 Torarten und Breite, 8 Gebäudearten, 4 Leitungsarten |
| Auswahl: Flächen, Wege | 15 Flächenarten; Belag und Breite der Wege |
| Auswahl: Abstand, Maßstab … | Pflanzabstand, Maßstab 1:20 bis 1:1000, Gitter, Einrasten, Vorgaben |

Wer eine Art wählt, bekommt gleich das passende Werkzeug. Die Statuszeile zeigt
die Vorgabe in eckigen Klammern und beim Ziehen die Maße.

## Besonderheiten

- **Katalog**: 114 Stücke in 9 Gruppen, davon 67 Pflanzen mit Angaben zu Höhe,
  Standort, Blüte oder Ernte. Breite, Tiefe und Drehung sind einstellbar.
- **Füllen** findet die von Linien umschlossene Fläche, auch bei schrägen Grenzen.
- **Sonne und Schatten**: Schatten von Gebäuden, Bäumen, Hecken und Mauern für den
  21. eines Monats, Uhrzeit, Breitengrad und Nordrichtung.
- **Pflanzen- und Materialliste**: Quadratmeter, Längen, Stückzahlen und
  Richtwerte für Saatgut, Pflanzen und Schüttgut.
- **Grenzabstände prüfen**: meldet Gehölze und Hecken, die zu nah an der Linie
  *Grundstücksgrenze* stehen. Voreingestellt sind 0,50 m bis 2 m Höhe und 2,00 m
  darüber (Sachsen, innerhalb bebauter Ortsteile, § 8 SächsNRG).

**Gut zu wissen**

- Die Beschriftung nennt die ganze Fläche. Liste und Legende ziehen ab, was
  vollständig darauf liegt (Haus, Terrasse, Beet). Bei teilweiser Überdeckung ist
  das eine Näherung.
- Schatten: ebenes Gelände, Gebäude als Quader, übliche Höhen aus dem Katalog.
  Die Uhrzeit gilt für 15° Ost; weiter westlich steht die Sonne später dort.
- Schatten, Legende und Maße ändern sich nicht von selbst mit: neu zeichnen
  bzw. *Legende aktualisieren*.
- Grenzabstände sind Landesrecht; die Werte im Fenster *Bericht* anpassen.
- Zum Füllen müssen sich Linien an den Enden treffen; bloßes Kreuzen genügt nicht.
- Drehen, Zentrieren, Einrichten und Umrechnen lassen sich nicht mit *Rückgängig*
  zurücknehmen.
- Zum Drucken in A3 im Druckdialog unter *Optionen* „A3“ wählen.

## Was aus GeoDraw dabei ist

Zeiger, Drehen, Zoom, Text, Linie, Rechteck, abgerundetes Rechteck, Ellipse,
Bogen, Linienzug, Kurve, Bitmap-Werkzeuge; Farben, Raster, Verläufe,
Linienstärke und Pfeile; Spiegeln, Drehen, Neigen, Größe; Gruppieren,
Ausrichten, Reihenfolge; Duplizieren, Einfügen in Formen, Form erzeugen;
Schriften und Absätze; Lineale, Gitter, Hilfslinien; Grafik importieren und
exportieren; Blattgröße, Drucken. Alle diese Befehle wirken auch auf Zäune,
Flächen und Pflanzen. Keine Benutzerebenen, kein Vorlagen-Assistent.

## Technik

- Der Kopf von `garten.goc` erklärt Aufbau, Dateien und die Marken, an denen das
  Programm seine Objekte wiedererkennt.
- Neue Pflanzen: `gsym.goh`, Flächenarten: `garea.goh`, Linienarten: `gobj.goh`;
  dort steht jeweils, was zu ergänzen ist.
- `tools/make_icon.py` erzeugt die Symbole, `tools/pruefe_tasten.py` prüft die
  unterstrichenen Buchstaben der Menüs, `tools/make_englisch.py` erzeugt die
  englische Ausgabe.
- Kennung GART, Dokumente GARD, Hersteller-ID 16506.

## Bauen

Mit dem FreeGEOS-SDK (bluewaysw/pcgeos, CI-latest) und Open Watcom 2:

```
cp -r Gartenplan $LOCAL_ROOT/Appl/Gartenplan
cd $LOCAL_ROOT/Appl/Gartenplan
mkmf && pmake depend
pmake garten.geo gartenec.geo
```

Die englische Ausgabe entsteht aus demselben Quelltext. Ihre Texte stehen in
`englisch/texte.txt`; fehlt dort einer oder wurde der deutsche geändert, bricht das
Skript mit einer Meldung ab:

```
python3 tools/make_englisch.py
cp -r GardenPlan $LOCAL_ROOT/Appl/GardenPlan
cd $LOCAL_ROOT/Appl/GardenPlan
mkmf && pmake depend
pmake garden.geo gardenec.geo
```

---

2026 © Johannes Möller, Syhra · Apache-2.0

## Echte GeoWrite-Hilfe (25. Dezember 2026)

Aus `hilfe/gartenplan-de.txt` und `hilfe/gartenplan-en.txt` wurde die compilierte Hilfedatei `fertig/GARTENH.000` („Gartenplan Hilfe“), `fertig/GARDENH.000` („Garden Plan Help“) erzeugt (mit `tools/hilfe.py`; Inhaltsverzeichnis mit blauen Pfeilen). Sie gehört nach `USERDATA\HELP`; F1 bzw. das Fragezeichen öffnet sie. Nur eine Sprachfassung mit demselben Langnamen darf dort liegen. Version 1.0.1: sprechende Namen im Quelltext (siehe `ARCHITEKTUR.md`), Verhalten unverändert, noch nicht hochgeladen. Version 1.0.2 (28. Dezember 2026, lokal, noch nicht hochgeladen): KI-Zeile im Info-Fenster („Programmiert mit Hilfe von KI (Muse, ChatGPT und Claude)“, englisch „Programmed with the help of AI (Muse, ChatGPT and Claude)“), sonst unverändert.
