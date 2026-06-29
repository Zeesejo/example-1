# Woche 11 - Pixel Garten
# Pflanze deinen eigenen Garten!
#
# Wiederholung:
#   W2  - for, while, if/elif/else, random
#   W3  - Rekursion (Baeume)
#   W4  - Liste von Dicts (Pflanzen)
#   W8  - JSON speichern und laden
#
# Steuerung:
#   T  -> Baum pflanzen
#   F  -> Blume pflanzen
#   B  -> Busch pflanzen
#   R  -> Regen an/aus
#   S  -> Garten speichern
#   L  -> Garten laden
#   N  -> Neuer leerer Garten

import py5
import random
import json

BREITE     = 1200
HOEHE      = 900
SPEICHER   = "pixel_garten.json"

GITTER_SP  = 16    # Spalten
GITTER_ZE  = 12    # Zeilen
ZELLE_B    = BREITE // GITTER_SP
ZELLE_H    = (HOEHE - 80) // GITTER_ZE

# --- Zustand ---
pflanzen      = []   # Liste von Dicts - Woche 4
regen_tropfen = []
regnet        = False


# -------------------------------------------------------
# WIEDERHOLUNG W4: Liste von Dicts
# Jede Pflanze ist ein Dict mit Position, Typ, Wachstum
# -------------------------------------------------------

def zelle_mitte(spalte, zeile):
    x = spalte * ZELLE_B + ZELLE_B // 2
    y = 80 + zeile * ZELLE_H + ZELLE_H // 2
    return x, y


def zelle_belegt(spalte, zeile):
    for p in pflanzen:
        if p["spalte"] == spalte and p["zeile"] == zeile:
            return True
    return False


def maus_zu_zelle():
    spalte = py5.mouse_x // ZELLE_B
    zeile  = (py5.mouse_y - 80) // ZELLE_H
    if 0 <= spalte < GITTER_SP and 0 <= zeile < GITTER_ZE:
        return int(spalte), int(zeile)
    return None, None


def pflanze_hinzufuegen(typ):
    spalte, zeile = maus_zu_zelle()
    if spalte is None:
        return
    if zelle_belegt(spalte, zeile):
        return
    pflanzen.append({        # Liste.append - Woche 4
        "spalte":   spalte,
        "zeile":    zeile,
        "typ":      typ,     # "baum", "blume" oder "busch"
        "wachstum": 0.0,     # waechst von 0.0 bis 1.0
        "alter":    0,
    })


# -------------------------------------------------------
# WIEDERHOLUNG W8: JSON speichern und laden
# -------------------------------------------------------

def speichern():
    with open(SPEICHER, "w") as datei:
        json.dump(pflanzen, datei, indent=2)
    print("Garten gespeichert!")


def laden():
    global pflanzen
    try:
        with open(SPEICHER, "r") as datei:
            pflanzen = json.load(datei)
        print("Garten geladen!")
    except FileNotFoundError:
        print("Keine gespeicherte Datei gefunden.")


def regen_erstellen():
    regen_tropfen.clear()
    for _ in range(120):
        regen_tropfen.append([
            random.randint(0, BREITE),
            random.randint(-HOEHE, 0),
            random.randint(4, 10),
        ])


# -------------------------------------------------------
# WIEDERHOLUNG W3: Rekursion
# Baum wird rekursiv gezeichnet - Stamm teilt sich in Aeste
# -------------------------------------------------------

def zeichne_ast(x, y, laenge, tiefe):
    if tiefe == 0 or laenge < 4:    # Basisfall - Woche 3
        return
    # Stamm / Ast zeichnen
    py5.stroke(101, 67, 33)
    py5.stroke_weight(tiefe)
    py5.line(x, y, x, y - laenge)
    # Ein paar Blaetter oben dran
    py5.no_stroke()
    py5.fill(34, random.randint(120, 180), 34, 180)
    py5.circle(x + random.randint(-8, 8), y - laenge + random.randint(-6, 6), tiefe * 5)
    # Rekursion: links und rechts weiterzeichnen - Woche 3
    zeichne_ast(x - laenge // 3, y - laenge, laenge * 2 // 3, tiefe - 1)
    zeichne_ast(x + laenge // 3, y - laenge, laenge * 2 // 3, tiefe - 1)


def zeichne_baum(mx, my, wachstum):
    tiefe  = int(wachstum * 4)    # maximal Tiefe 4
    if tiefe < 1:
        py5.fill(101, 67, 33)
        py5.no_stroke()
        py5.circle(mx, my, 6)
        return
    laenge = int(ZELLE_H * 0.35 * wachstum)
    zeichne_ast(mx, my + ZELLE_H // 3, laenge, tiefe)


# -------------------------------------------------------
# WIEDERHOLUNG W2: for-Schleife fuer Blume
# -------------------------------------------------------

def zeichne_blume(mx, my, wachstum):
    if wachstum < 0.1:
        py5.fill(180, 120, 60)
        py5.no_stroke()
        py5.circle(mx, my, 6)
        return
    # Stiel
    py5.stroke(34, 139, 34)
    py5.stroke_weight(2)
    stiel_laenge = int(ZELLE_H * 0.35 * wachstum)
    boden = my + ZELLE_H // 3 - stiel_laenge
    py5.line(mx, my + ZELLE_H // 3, mx, boden)
    # Blaetter mit for-Schleife - Woche 2
    groesse = int(ZELLE_B * 0.28 * wachstum)
    py5.no_stroke()
    for i in range(6):                               # for - Woche 2
        winkel = (py5.TWO_PI / 6) * i
        bx = mx + py5.cos(winkel) * groesse
        by = boden + py5.sin(winkel) * groesse
        py5.fill(255, int(80 + wachstum * 120), 180)
        py5.circle(bx, by, groesse)
    # Mitte
    py5.fill(255, 220, 50)
    py5.circle(mx, boden, groesse * 0.7)


# -------------------------------------------------------
# WIEDERHOLUNG W2: while-Schleife fuer Busch
# -------------------------------------------------------

def zeichne_busch(mx, my, wachstum):
    if wachstum < 0.05:
        py5.fill(100, 160, 60)
        py5.no_stroke()
        py5.circle(mx, my, 6)
        return
    py5.no_stroke()
    max_r   = int(ZELLE_B * 0.42 * wachstum)
    if max_r < 2:
        return
    i       = max_r
    schritt = max(2, max_r // 4)
    while i > 3:                                     # while - Woche 2
        py5.fill(40, random.randint(130, 180), 40, 160)
        ox = random.randint(-max_r // 3, max_r // 3)
        oy = random.randint(-max_r // 4, max_r // 4)
        py5.circle(mx + ox, my + oy, i * 2)
        i -= schritt


def zeichne_pflanze(p):
    mx, my = zelle_mitte(p["spalte"], p["zeile"])
    if p["typ"] == "baum":
        zeichne_baum(mx, my, p["wachstum"])
    elif p["typ"] == "blume":
        zeichne_blume(mx, my, p["wachstum"])
    elif p["typ"] == "busch":
        zeichne_busch(mx, my, p["wachstum"])


def zeichne_gitter():
    py5.stroke(180, 220, 140, 60)
    py5.stroke_weight(1)
    py5.no_fill()
    for sp in range(GITTER_SP):
        for ze in range(GITTER_ZE):
            x = sp * ZELLE_B
            y = 80 + ze * ZELLE_H
            py5.rect(x, y, ZELLE_B, ZELLE_H)


def zeichne_regen():
    py5.stroke(120, 180, 255, 160)
    py5.stroke_weight(1.5)
    for tropfen in regen_tropfen:
        py5.line(tropfen[0], tropfen[1], tropfen[0] - 2, tropfen[1] + tropfen[2] * 3)
        tropfen[1] += tropfen[2] * 4
        if tropfen[1] > HOEHE:
            tropfen[1] = random.randint(-80, 0)
            tropfen[0] = random.randint(0, BREITE)


def zeichne_hud():
    py5.fill(30, 60, 30)
    py5.no_stroke()
    py5.rect(0, 0, BREITE, 70)
    py5.fill(200, 255, 180)
    py5.text_size(16)
    py5.text_align(py5.CENTER, py5.CENTER)
    py5.text("T = Baum   F = Blume   B = Busch   R = Regen   S = Speichern   L = Laden   N = Neu",
             BREITE / 2, 25)
    if regnet:
        py5.fill(120, 200, 255)
    else:
        py5.fill(150, 150, 150)
    py5.text("Regen: " + ("AN" if regnet else "AUS") + "   |   Pflanzen: " + str(len(pflanzen)),
             BREITE / 2, 50)


# -------------------------------------------------------
# py5
# -------------------------------------------------------

def setup():
    py5.size(BREITE, HOEHE)
    py5.text_font(py5.create_font("SansSerif", 16))
    regen_erstellen()


def draw():
    py5.background(34, 85, 34)
    zeichne_gitter()

    for p in pflanzen:                               # for - Woche 2
        if p["wachstum"] < 1.0:
            p["wachstum"] = min(1.0, p["wachstum"] + 0.008)
        p["alter"] += 1
        zeichne_pflanze(p)

    if regnet:
        zeichne_regen()

    zeichne_hud()


def key_pressed():
    global regnet, pflanzen
    if py5.key == "t" or py5.key == "T":
        pflanze_hinzufuegen("baum")
    elif py5.key == "f" or py5.key == "F":
        pflanze_hinzufuegen("blume")
    elif py5.key == "b" or py5.key == "B":
        pflanze_hinzufuegen("busch")
    elif py5.key == "r" or py5.key == "R":
        regnet = not regnet
    elif py5.key == "s" or py5.key == "S":
        speichern()
    elif py5.key == "l" or py5.key == "L":
        laden()
    elif py5.key == "n" or py5.key == "N":
        pflanzen = []


py5.run_sketch()
