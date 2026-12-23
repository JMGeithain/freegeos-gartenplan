#!/usr/bin/env python3
"""Programm-, Dokument- und Werkzeugsymbole von Gartenplan, in den
16 GEOS-Farben auf durchsichtigem Grund.

Programmsymbol: ein Garten von oben - Rasen, Haus mit rotem Dach, heller
Weg, Teich, zwei Baeume und ein Blumenbeet.
Dokumentsymbol: derselbe Garten kleiner auf einem Blatt mit Eselsohr und
zwei Blaettern dahinter.
Werkzeuge (GTool...) und Knoepfe der Leiste (GPick...): 19x15 Punkte; jede
Funktion unten zeichnet eins.

Erzeugt Gartenplan/gicon.goh und Vorschaubilder in icon/.
Aufruf:  python3 make_icon.py"""
import math
import os
from PIL import Image

here = os.path.dirname(os.path.abspath(__file__))
GEOS = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),
        (170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),
        (255,85,255),(255,255,85),(255,255,255)]
T = -1
BLACK, BLUE, GREEN, CYAN, RED, VIOLET, BROWN, LGRAY = range(8)
DGRAY, LBLUE, LGREEN, LCYAN, LRED, PINK, YELLOW, WHITE = range(8, 16)


def new(w, h):
    return [[T] * w for _ in range(h)]


def dot(img, x, y, c):
    if 0 <= y < len(img) and 0 <= x < len(img[0]):
        img[y][x] = c


def rect(img, x0, y0, x1, y1, c):
    """Rechteck fuellen; x1/y1 gehoeren nicht mehr dazu"""
    for y in range(y0, y1):
        for x in range(x0, x1):
            dot(img, x, y, c)


def frame(img, x0, y0, x1, y1, c, fill=None):
    """Rahmen, auf Wunsch gefuellt; x1/y1 gehoeren nicht mehr dazu"""
    rect(img, x0, y0, x1, y1, c)
    rect(img, x0 + 1, y0 + 1, x1 - 1, y1 - 1, T if fill is None else fill)


def line(img, x0, y0, x1, y1, c, dash=0):
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    for i in range(n + 1):
        if dash and i % (dash + 2) >= dash:
            continue
        dot(img, round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), c)


def disk(img, cx, cy, rx, ry, c, edge=None):
    """Ellipse um (cx, cy); edge = Farbe des Rands"""
    ins = lambda x, y: ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1
    for y in range(len(img)):
        for x in range(len(img[0])):
            if not ins(x, y):
                continue
            rim = not (ins(x - 1, y) and ins(x + 1, y) and ins(x, y - 1) and ins(x, y + 1))
            dot(img, x, y, edge if rim and edge is not None else c)


GLYPH = {'1': '.#.##..#..#.###', '0': '####.##.##.####', 'm': '...###.#.##.#.#', 'N': '#.####.##.##.##',
         ':': '....#.....#....', 'A': '.#.#.#####.##.#', '2': '##...#.#.#..###', '5': '####..##...###.',
         '+': '....#.###.#....', 'a': '...##.####.####'}


def text(img, x, y, s, c):
    """kleine Schrift, 3x5 Punkte je Zeichen"""
    for ch in s:
        for i, v in enumerate(GLYPH[ch]):
            if v == '#':
                dot(img, x + i % 3, y + i // 3, c)
        x += 4


def tree(img, cx, cy, r, blossom=None):
    disk(img, cx, cy, r, r, LGREEN if r > 2.4 else GREEN, GREEN)
    if r > 3:
        dot(img, round(cx), round(cy), BROWN)
    if blossom:
        for x, y in ((-1, -2), (2, 0), (-2, 1), (1, 2)):
            dot(img, round(cx) + x, round(cy) + y, blossom)


def garden(img, x0, y0, w, h):
    """Garten im Feld x0,y0,w,h"""
    x1, y1 = x0 + w, y0 + h
    frame(img, x0, y0, x1, y1, BLACK, LGREEN)
    s = w / 54
    hx, hy = x0 + round(5 * s), y0 + round(4 * s)
    hw, hh = max(5, round(19 * s)), max(4, round(14 * s))
    # Weg vom Haus nach unten
    px = hx + hw // 2
    rect(img, px - max(0, round(1.5 * s)), hy + hh, px + max(1, round(2.5 * s)), y1 - 1, YELLOW)
    frame(img, hx, hy, hx + hw, hy + hh, BLACK, LRED)
    rect(img, hx + 1, hy + hh // 2, hx + hw - 1, hy + hh - 1, RED)
    # Teich rechts unten, Baeume
    disk(img, x0 + 41 * s, y0 + h - 1 - 8 * s, 8.4 * s, 4.8 * s, LCYAN, BLUE)
    tree(img, x0 + 36 * s, y0 + 9 * s, max(1.5, 6.2 * s))
    if w > 24:
        tree(img, x0 + 47 * s, y0 + 11 * s, 4.2 * s, LRED if w > 36 else None)
        bx, by = x0 + round(4 * s), y0 + h - 1 - round(10 * s)
        frame(img, bx, by, bx + round(10 * s), by + round(7 * s), BROWN, GREEN)
        for i in range(max(2, round(4 * s))):
            dot(img, bx + 2 + 2 * i, by + 2 + (i & 1) * max(1, round(2 * s)), (PINK, YELLOW, WHITE)[i % 3])


def page(img, x, y, w, h, ear):
    """Blatt Papier mit grauem Rand und Eselsohr"""
    rect(img, x, y, x + w, y + h, DGRAY)
    rect(img, x + 1, y + 1, x + w - 1, y + h - 1, WHITE)
    for i in range(ear):
        rect(img, x + w - ear + i, y + i, x + w, y + i + 1, T)
        img[y + i][x + w - ear + i] = DGRAY
        img[y + ear - 1][x + w - ear + i] = DGRAY


def app_icon(W, H):
    img = new(W, H)
    x, y, w, h = {64: (5, 1, 54, 38), 48: (4, 1, 40, 28), 32: (3, 1, 26, 18), 15: (0, 1, 15, 13)}[W]
    garden(img, x, y, w, h)
    return img


def doc_icon(W, H):
    img = new(W, H)
    fx, fy, fw, fh, d, ear = {64: (4, 8, 48, 31, 4, 6), 48: (3, 6, 36, 23, 3, 5),
                              32: (2, 4, 25, 15, 2, 4), 15: (0, 4, 11, 11, 2, 3)}[W]
    for i in (2, 1):
        page(img, fx + d * i, fy - d * i * 3 // 4 if W > 15 else fy - 2 * i, fw, fh, 0)
    page(img, fx, fy, fw, fh, ear)
    if W > 15:
        m = ear // 2 + 1
        garden(img, fx + m, fy + ear, fw - 2 * m - 1, fh - ear - m + 1)
    else:
        frame(img, 2, 7, 9, 14, GREEN, LGREEN)
        rect(img, 3, 8, 6, 10, RED)
    return img


# ---- Werkzeuge: jede Funktion bekommt ein leeres Bild 19 x 15 ----
def arrows(i, x0, x1, y):
    """roter Masspfeil"""
    line(i, x0, y, x1, y, RED)
    for d in (-1, 1):
        dot(i, x0 + 1, y + d, RED)
        dot(i, x1 - 1, y + d, RED)


def t_line(i):                                  # Zaun
    for x in (2, 6, 10, 14):
        rect(i, x, 3, x + 2, 13, BROWN)
        dot(i, x, 2, BROWN)
    rect(i, 0, 5, 18, 7, BROWN); rect(i, 0, 10, 18, 12, BROWN)
def t_gate(i):
    rect(i, 0, 9, 4, 12, BLACK); rect(i, 15, 9, 19, 12, BLACK)
    rect(i, 4, 1, 6, 10, BROWN)
    for x, y in ((7, 1), (8, 1), (9, 2), (10, 2), (11, 3), (12, 4), (13, 5), (13, 6), (14, 7), (14, 8)):
        dot(i, x, y, DGRAY)
def t_house(i):
    frame(i, 1, 2, 18, 13, BLACK, LRED); rect(i, 2, 8, 17, 12, RED); line(i, 1, 7, 17, 7, BLACK)
def t_pipe(i):
    line(i, 0, 10, 12, 10, BLUE, 3); line(i, 12, 10, 12, 4, BLUE); disk(i, 12, 4, 2.3, 2.3, LCYAN, BLUE)
    for x, y in ((15, 2), (16, 4), (15, 6)): dot(i, x, y, LBLUE)
def t_slope(i):
    line(i, 1, 3, 17, 3, BROWN)
    for k, x in enumerate(range(1, 18, 2)): line(i, x, 3, x, 7 if k & 1 else 12, BROWN)
def t_rect(i):
    frame(i, 1, 2, 18, 13, GREEN, LGREEN)
    for x, y in ((4, 5), (9, 4), (14, 6), (6, 9), (12, 10)): dot(i, x, y, GREEN); dot(i, x + 1, y - 1, GREEN)
def t_oval(i): disk(i, 9, 7, 8.4, 5.6, LGREEN, GREEN)
def t_free(i):
    disk(i, 6, 6, 5.5, 4.4, LGREEN, GREEN); disk(i, 12, 9, 5.6, 4.2, LGREEN, GREEN); disk(i, 8.6, 7.3, 4.4, 3.2, LGREEN)
def t_poly(i):
    P = [(2, 4), (9, 1), (16, 5), (13, 12), (4, 12)]
    for y in range(15):
        xs = []
        for a, b in zip(P, P[1:] + P[:1]):
            if (a[1] > y) != (b[1] > y): xs.append(a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]))
        xs.sort()
        if len(xs) > 1: rect(i, round(xs[0]), y, round(xs[1]) + 1, y + 1, LGREEN)
    for a, b in zip(P, P[1:] + P[:1]): line(i, *a, *b, GREEN)
    for x, y in P: rect(i, x - 1, y - 1, x + 2, y + 2, BLACK); dot(i, x, y, WHITE)
def t_fill(i):                                  # Giesskanne ueber Rasen
    rect(i, 1, 9, 18, 14, LGREEN); line(i, 1, 13, 17, 13, BLACK); line(i, 1, 8, 1, 13, BLACK); line(i, 17, 8, 17, 13, BLACK)
    frame(i, 9, 2, 15, 8, BLUE, LBLUE); line(i, 4, 3, 8, 6, BLUE); line(i, 3, 2, 5, 4, BLUE)
    line(i, 15, 3, 17, 4, BLUE); line(i, 17, 4, 15, 6, BLUE)
    for x, y in ((2, 5), (3, 7), (4, 5), (5, 8)): dot(i, x, y, LCYAN if y < 7 else BLUE)
def t_path(i):
    rect(i, 0, 4, 19, 11, YELLOW); line(i, 0, 4, 18, 4, DGRAY); line(i, 0, 10, 18, 10, DGRAY)
    for x, y in ((2, 6), (6, 8), (10, 6), (14, 8), (17, 6)): dot(i, x, y, DGRAY)
def t_curve(i):
    for x in range(19):
        c = 7 + 3.6 * math.sin(x / 18 * 2 * math.pi)
        rect(i, x, round(c - 2), x + 1, round(c + 3), YELLOW)
        dot(i, x, round(c - 3), DGRAY); dot(i, x, round(c + 3), DGRAY)
def t_symbol(i): tree(i, 9, 7, 6.7, LRED); rect(i, 8, 6, 11, 9, BROWN)
def t_row(i):
    for x in (3, 9, 15): tree(i, x, 6, 2.7)
    arrows(i, 3, 15, 12)
def t_label(i):
    rect(i, 0, 1, 19, 14, LGREEN); text(i, 2, 4, 'Aa', BLACK); text(i, 11, 5, 'm', BLACK)
    text(i, 15, 2, '2', BLACK); line(i, 2, 11, 15, 11, BLACK)
def t_dim(i):
    line(i, 1, 2, 1, 12, DGRAY); line(i, 17, 2, 17, 12, DGRAY); arrows(i, 1, 17, 10); text(i, 5, 3, '15', BLACK)
def t_level(i):
    text(i, 4, 1, '+05', BLACK)
    for k in range(6): line(i, 4 + k, 8 + k, 14 - k, 8 + k, BLACK)
    for k in range(1, 5): line(i, 5 + k, 8 + k, 13 - k, 8 + k, WHITE)
    line(i, 0, 14, 18, 14, BROWN)


def p_catalog(i):                               # vier Stuecke
    tree(i, 4, 3.5, 3.2); tree(i, 14, 3.5, 3.2, LRED)
    frame(i, 1, 9, 8, 14, BROWN, YELLOW); disk(i, 14, 11, 3.6, 2.6, LCYAN, BLUE)
def p_exact(i): frame(i, 5, 1, 18, 10, GREEN, LGREEN); arrows(i, 5, 17, 12); line(i, 2, 1, 2, 9, RED); [dot(i, x, y, RED) for x in (1, 3) for y in (2, 8)]
def p_exactline(i):
    rect(i, 1, 4, 18, 6, BROWN); arrows(i, 1, 17, 10)
    for x in (1, 9, 16): rect(i, x, 1, x + 2, 8, BROWN)
def p_level(i): t_level(i); rect(i, 15, 9, 19, 13, T); line(i, 15, 10, 15, 13, BROWN); line(i, 17, 10, 17, 13, BROWN)
def p_frame(i):
    frame(i, 1, 1, 18, 14, BLACK, WHITE); rect(i, 2, 2, 12, 9, LGREEN); line(i, 12, 1, 12, 9, BLACK)
    for y, c in ((3, RED), (5, GREEN), (7, BLUE)): rect(i, 14, y, 17, y + 1, c)
    line(i, 1, 9, 17, 9, BLACK); rect(i, 3, 11, 11, 12, BLACK)
def p_legend(i):
    frame(i, 1, 0, 18, 15, BLACK, WHITE)
    for y, c in ((2, LGREEN), (6, YELLOW), (10, LCYAN)): frame(i, 3, y, 8, y + 3, DGRAY, c); line(i, 10, y + 1, 15, y + 1, BLACK)
def p_sun(i):
    disk(i, 5, 5, 3.2, 3.2, YELLOW, BROWN)
    for x, y in ((5, 0), (0, 5), (1, 1), (9, 1), (1, 9)): dot(i, x, y, BROWN)
    for y in range(8, 14):
        for x in range(8 + (y - 8), 19):
            if (x + y) & 1 and y > 9: dot(i, x, y, DGRAY)
    tree(i, 11, 8, 2.7)
def p_list(i):
    frame(i, 3, 0, 16, 15, BLACK, WHITE)
    for y in (3, 6, 9, 12): dot(i, 5, y, GREEN); dot(i, 6, y, GREEN); line(i, 8, y, 13, y, BLACK)
def p_check(i):
    line(i, 2, 0, 2, 14, BLACK, 4); tree(i, 13, 7, 4.6); line(i, 3, 12, 13, 12, RED)
    for d in (-1, 1): dot(i, 4, 12 + d, RED); dot(i, 12, 12 + d, RED)
def p_rotate(i):
    frame(i, 1, 6, 11, 14, BLACK, LGREEN)
    for x, y in ((8, 3), (9, 2), (10, 1), (11, 1), (12, 1), (13, 2), (14, 3), (15, 4), (15, 5), (15, 6), (15, 7)): dot(i, x, y, RED)
    line(i, 13, 7, 17, 7, RED); line(i, 14, 8, 16, 8, RED); dot(i, 15, 9, RED)
def p_center(i):
    frame(i, 0, 0, 19, 15, BLACK, WHITE); frame(i, 6, 5, 13, 10, GREEN, LGREEN)
    for x, y, a, b in ((2, 7, 4, 7), (14, 7, 16, 7), (9, 2, 9, 3), (9, 11, 9, 12)): line(i, x, y, a, b, RED)
def p_line(i):
    line(i, 0, 1, 18, 1, BLACK, 4); line(i, 0, 5, 18, 5, BROWN); dot(i, 0, 5, BROWN)
    for x in range(1, 19, 4): dot(i, x, 4, BROWN)
    rect(i, 0, 8, 19, 10, DGRAY); rect(i, 0, 12, 19, 15, GREEN)
def p_gate(i): t_gate(i); rect(i, 0, 12, 19, 15, T); arrows(i, 4, 14, 13)
def p_house(i):
    frame(i, 0, 1, 9, 8, BLACK, LRED); line(i, 0, 4, 8, 4, BLACK)
    frame(i, 10, 1, 19, 8, BLACK, LGRAY); frame(i, 0, 9, 9, 15, BLACK, YELLOW); frame(i, 10, 9, 19, 15, BLACK, LCYAN)
    line(i, 14, 9, 14, 14, BLACK)
def p_pipe(i):
    line(i, 0, 2, 18, 2, BLUE, 4); line(i, 0, 6, 18, 6, BROWN, 3); line(i, 0, 10, 18, 10, RED, 5); line(i, 0, 13, 18, 13, LBLUE, 1)
def p_area(i):
    for k, c in enumerate((LGREEN, YELLOW, BROWN, LCYAN, LGRAY, GREEN)):
        x, y = k % 3 * 6, k // 3 * 7
        frame(i, x, y + 1, x + 7, y + 8, BLACK, c)
def p_path(i):
    rect(i, 0, 2, 14, 13, YELLOW); line(i, 0, 2, 13, 2, DGRAY); line(i, 0, 12, 13, 12, DGRAY)
    for x, y in ((2, 5), (7, 4), (11, 6), (4, 9), (9, 10)): dot(i, x, y, DGRAY)
    line(i, 16, 2, 16, 12, RED)
    for d in (15, 17): dot(i, d, 3, RED); dot(i, d, 11, RED)
def p_space(i):
    tree(i, 3, 5, 2.7); tree(i, 15, 5, 2.7); line(i, 3, 9, 3, 13, DGRAY); line(i, 15, 9, 15, 13, DGRAY); arrows(i, 3, 15, 11)
def p_scale(i):
    text(i, 1, 2, '1:50', BLACK)
    for k in range(4): frame(i, 1 + 4 * k, 9, 6 + 4 * k, 13, BLACK, BLACK if k & 1 else WHITE)
def p_grid(i):
    for x in range(1, 19, 4): line(i, x, 1, x, 13, LBLUE)
    for y in range(1, 14, 4): line(i, 1, y, 17, y, LBLUE)
def p_snap(i):                                  # Magnet
    disk(i, 9, 6, 6.4, 5.6, RED); disk(i, 9, 6, 3, 2.6, T); rect(i, 0, 7, 19, 15, T)
    rect(i, 3, 6, 6, 10, RED); rect(i, 13, 6, 16, 10, RED); rect(i, 3, 10, 6, 13, LGRAY); rect(i, 13, 10, 16, 13, LGRAY)
def p_opts(i):
    for y, on in ((1, 1), (6, 0), (11, 1)):
        frame(i, 2, y, 6, y + 4, BLACK, WHITE); line(i, 8, y + 2, 16, y + 2, BLACK)
        if on: rect(i, 3, y + 1, 5, y + 3, GREEN)


TOOLS = [('GToolLine', t_line), ('GToolGate', t_gate), ('GToolHouse', t_house), ('GToolPipe', t_pipe),
         ('GToolSlope', t_slope), ('GToolRect', t_rect), ('GToolOval', t_oval), ('GToolFree', t_free),
         ('GToolPoly', t_poly), ('GToolFill', t_fill), ('GToolPath', t_path), ('GToolCurve', t_curve),
         ('GToolSymbol', t_symbol), ('GToolRow', t_row), ('GToolLabel', t_label), ('GToolDim', t_dim),
         ('GToolLevel', t_level), ('GPickCatalog', p_catalog), ('GPickExact', p_exact),
         ('GPickExactLine', p_exactline), ('GPickLevel', p_level), ('GPickFrame', p_frame),
         ('GPickLegend', p_legend), ('GPickSun', p_sun), ('GPickList', p_list), ('GPickCheck', p_check),
         ('GPickRotate', p_rotate), ('GPickCenter', p_center), ('GPickLine', p_line), ('GPickGate', p_gate),
         ('GPickHouse', p_house), ('GPickPipe', p_pipe), ('GPickArea', p_area), ('GPickPath', p_path),
         ('GPickSpace', p_space), ('GPickScale', p_scale), ('GPickGrid', p_grid), ('GPickSnap', p_snap),
         ('GPickOpts', p_opts)]


def bitmap(img):
    """je Zeile erst die Maske, dann 4 Bit je Punkt"""
    w = len(img[0])
    out = []
    for row in img:
        for x in range(0, w, 8):
            out.append(sum(0x80 >> k for k in range(8) if x + k < w and row[x + k] != T))
        for x in range(0, w, 2):
            a = max(row[x], 0)
            b = max(row[x + 1], 0) if x + 1 < w else 0
            out.append((a << 4) | b)
    return out


def moniker(name, size, style, img):
    d = bitmap(img)
    w, h = len(img[0]), len(img)
    data = ',\n'.join('\t\t' + ', '.join('0x%02x' % v for v in d[i:i + 16])
                      for i in range(0, len(d), 16))
    return ('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n'
            '    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n'
            '\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
            '%s,\n\tGSEndString()\n    }\n}\n\n' % (name, size, style, w, h, len(d) + 6, w, h, data))


SIZES = [('Large', 'large', 'icon', 64, 40), ('Small', 'standard', 'icon', 48, 30),
         ('Tiny', 'tiny', 'icon', 32, 20), ('Mini', 'tiny', 'tool', 15, 15)]
out = ['/* Erzeugt von tools/make_icon.py - Programm-, Dokument- und\n'
       ' * Werkzeugsymbole von Gartenplan (durchsichtig) */\n\n']
icons, tools = [], []
for pre, fn in (('G', app_icon), ('GDoc', doc_icon)):
    for name, size, style, w, h in SIZES:
        img = fn(w, h)
        icons.append(img)
        out.append(moniker('%s%sIconMoniker' % (pre, name), size, style, img))
for name, fn in TOOLS:
    img = new(19, 15)
    fn(img)
    tools.append(img)
    out.append(moniker(name + 'Moniker', 'tiny', 'tool', img))
with open(os.path.join(here, '..', 'Gartenplan', 'gicon.goh'), 'w', newline='\n') as f:
    f.write(''.join(out))


def paste(prev, img, x, y, z):
    im = Image.new('RGBA', (len(img[0]), len(img)), (0, 0, 0, 0))
    for yy, rw in enumerate(img):
        for xx, v in enumerate(rw):
            if v != T:
                im.putpixel((xx, yy), GEOS[v] + (255,))
    im = im.resize((im.width * z, im.height * z), Image.NEAREST)
    prev.paste(im, (x, y), im)
    return im.width


# Vorschau, vierfach vergroessert: oben Symbole, darunter Werkzeuge
prev = Image.new('RGB', (1120, 180 + 3 * 76), (200, 200, 200))
x = 8
for img in icons:
    x += paste(prev, img, x, 10, 3 if len(img[0]) > 20 else 4) + 8
for n, img in enumerate(tools):
    paste(prev, img, 8 + n % 13 * 85, 180 + n // 13 * 76, 4)
prev.save(os.path.join(here, '..', 'icon', 'vorschau.png'))

# Programmsymbol zum Nachbearbeiten im Icon-Editor
pal = Image.new('P', (64, 40))
pal.putpalette([v for c in GEOS for v in c] + [0] * (768 - 48))
pal.putdata([LGRAY if v == T else v for row in icons[0] for v in row])
pal.save(os.path.join(here, '..', 'icon', 'gartenplan-64x40.pcx'))
