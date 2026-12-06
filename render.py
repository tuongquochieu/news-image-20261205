#!/usr/bin/env python3
"""Render the illustrated front page for Saturday 5 December 2026.

Code-rendered 1024x1024 PNG. Every story on the page happened or was
first reported on 5 December 2026; every number traces to the locked
final digest. Scenes are original vector shapes drawn with PIL.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
RED = (179, 32, 44)
NAVY = (18, 38, 58)
GOLD = (201, 162, 39)
MUTED = (92, 86, 74)
CARD = (255, 252, 245)
LINE = (196, 188, 168)
SKY = (168, 196, 220)
SAND = (226, 205, 160)
SEA = (84, 130, 168)
GREEN = (74, 124, 82)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def font(path, size):
    return ImageFont.truetype(path, size)


def tw(text, f):
    box = d.textbbox((0, 0), text, font=f)
    return box[2] - box[0]


def wrap(text, f, maxw):
    words = text.split()
    lines, cur = [], ""
    for word in words:
        trial = word if not cur else cur + " " + word
        if tw(trial, f) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def fit_lines(text, path, size, maxw, maxlines, minsize=10):
    """Shrink the font until the wrapped text fits; fail loudly if not."""
    while size >= minsize:
        f = font(path, size)
        lines = wrap(text, f, maxw)
        if len(lines) <= maxlines and all(tw(ln, f) <= maxw for ln in lines):
            return f, lines
        size -= 1
    raise AssertionError(f"text does not fit: {text!r}")


def draw_lines(x, y, lines, f, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


def one_line(x, y, text, path, size, maxw, fill, minsize=10, anchor_left=True):
    f, lines = fit_lines(text, path, size, maxw, 1, minsize)
    if anchor_left:
        d.text((x, y), lines[0], font=f, fill=fill)
    else:
        d.text((x - tw(lines[0], f), y), lines[0], font=f, fill=fill)
    return f


def chip(x, y, text, fill, fg=(255, 255, 255), size=12):
    f = font(SANS_B, size)
    w = tw(text, f) + 14
    d.rounded_rectangle([x, y, x + w, y + size + 9], radius=4, fill=fill)
    d.text((x + 7, y + 4), text, font=f, fill=fg)
    return w


STATUS_FILL = {
    "CONFIRMED": GREEN,
    "OFFICIAL": NAVY,
    "REPORTED": (150, 108, 24),
    "CLAIM": RED,
}


def status_chip(x, y, status):
    return chip(x, y, status, STATUS_FILL[status], size=11)


# ---------- drawn scenes (original shapes, one per story 1-13) ----------

def scene_box(x, y, w, h, sky=SKY):
    d.rectangle([x, y, x + w, y + h], fill=sky, outline=LINE)


def sc_ukraine(x, y, w, h):
    scene_box(x, y, w, h, (120, 140, 170))
    base = y + h - 4
    for i, frac in enumerate([0.5, 0.68, 0.4, 0.76, 0.56, 0.34]):
        bx = x + 10 + i * (w - 20) // 6
        d.rectangle([bx, base - h * frac, bx + max(10, w // 12), base], fill=(52, 58, 74))
    fx = x + w * 0.64
    d.polygon([(fx, base - h * 0.62), (fx + w * 0.05, base - h * 0.95),
               (fx + w * 0.1, base - h * 0.62)], fill=(240, 140, 40))
    d.polygon([(fx + w * 0.03, base - h * 0.62), (fx + w * 0.055, base - h * 0.82),
               (fx + w * 0.075, base - h * 0.62)], fill=(250, 200, 70))
    d.arc([x + 8, y + 2, x + w * 0.55, y + h * 0.8], 300, 40, fill=RED, width=3)
    d.line([(x + w * 0.52, y + h * 0.36), (fx + w * 0.04, base - h * 0.8)], fill=RED, width=3)


def sc_pakistan(x, y, w, h):
    scene_box(x, y, w, h, (196, 178, 140))
    d.polygon([(x, y + h), (x + w * 0.3, y + h * 0.35), (x + w * 0.55, y + h)], fill=(140, 110, 76))
    d.polygon([(x + w * 0.4, y + h), (x + w * 0.7, y + h * 0.45), (x + w, y + h)], fill=(160, 128, 88))
    cx = x + w * 0.52
    d.line([(cx - 22, y + h - 6), (cx, y + 12)], fill=INK, width=4)
    d.line([(cx + 22, y + h - 6), (cx, y + 12)], fill=INK, width=4)
    d.line([(cx - 15, y + h * 0.55), (cx + 15, y + h * 0.55)], fill=INK, width=3)
    d.ellipse([cx - 7, y + 6, cx + 7, y + 20], outline=INK, width=3)
    d.rectangle([x + 12, y + h - 20, x + 52, y + h - 6], fill=(90, 70, 50))


def sc_gaza(x, y, w, h):
    scene_box(x, y, w, h, (150, 170, 190))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=SEA)
    for i in range(4):
        tx = x + 16 + i * (w - 32) // 4
        d.polygon([(tx, y + h - 14), (tx + 22, y + h - 44), (tx + 44, y + h - 14)], fill=(232, 226, 210), outline=INK)
    for i in range(9):
        rx = x + 14 + i * (w - 28) // 9
        d.line([(rx, y + 8), (rx - 6, y + 26)], fill=(240, 248, 255), width=3)


def sc_forthood(x, y, w, h):
    scene_box(x, y, w, h, (170, 190, 215))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(110, 120, 96))
    fx = x + w * 0.5
    d.line([(fx, y + 4), (fx, y + h - 8)], fill=INK, width=4)
    fh = h * 0.52
    d.rectangle([fx, y + 5, fx + w * 0.34, y + 5 + fh * 0.45], fill=(40, 60, 130))
    for i in range(3):
        sy = y + 5 + fh * 0.45 + i * fh * 0.18
        d.rectangle([fx, sy, fx + w * 0.34, sy + fh * 0.12], fill=(200, 60, 60))
    d.rectangle([x + 10, y + h - 30, x + 46, y + h - 12], fill=(120, 116, 104))


def sc_gambia(x, y, w, h):
    scene_box(x, y, w, h, (190, 205, 170))
    cx, cy = x + w * 0.5, y + h * 0.64
    r = min(30, h * 0.32)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(120, 84, 50), outline=INK, width=3)
    d.ellipse([cx - r, cy - r - 6, cx + r, cy - r + 6], fill=(160, 116, 70), outline=INK, width=3)
    d.ellipse([cx - 7, y + 3, cx + 7, y + 17], fill=RED, outline=INK, width=2)
    d.line([(cx, y + 17), (cx, cy - r)], fill=INK, width=2)


def sc_houthi(x, y, w, h):
    scene_box(x, y, w, h, (150, 185, 210))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=SEA)
    d.rectangle([x + 14, y + h - 26, x + w - 14, y + h - 14], fill=(100, 96, 88))
    cx = x + w * 0.35
    d.line([(cx, y + h - 24), (cx, y + 10)], fill=INK, width=4)
    d.line([(cx, y + 10), (x + w - 16, y + 22)], fill=INK, width=4)
    d.arc([x + w * 0.3, y + 2, x + w - 6, y + h - 8], 200, 330, fill=RED, width=3)
    d.ellipse([x + w - 30, y + h - 34, x + w - 14, y + h - 18], fill=(240, 140, 40))


def sc_iran(x, y, w, h):
    scene_box(x, y, w, h, (140, 175, 205))
    d.rectangle([x, y + h - 14, x + w, y + h], fill=SEA)
    d.polygon([(x + 16, y + h - 16), (x + 30, y + h - 30), (x + w - 30, y + h - 30),
               (x + w - 16, y + h - 16)], fill=(70, 74, 84))
    d.rectangle([x + w * 0.55, y + h - 44, x + w * 0.7, y + h - 30], fill=(90, 94, 104))
    fx = x + w * 0.32
    d.polygon([(fx, y + h - 30), (fx + 9, y + h - 58), (fx + 18, y + h - 30)], fill=(240, 140, 40))
    d.polygon([(fx + 5, y + h - 30), (fx + 10, y + h - 48), (fx + 14, y + h - 30)], fill=(250, 200, 70))


def sc_doha(x, y, w, h):
    scene_box(x, y, w, h, (196, 204, 190))
    cx = x + w * 0.5
    d.pieslice([cx - 42, y + 8, cx + 42, y + h - 16], 180, 360, fill=(210, 190, 140), outline=INK, width=3)
    d.rectangle([cx - 52, y + h - 18, cx + 52, y + h - 8], fill=(150, 132, 96))
    d.line([(cx, y + 2), (cx, y + 14)], fill=INK, width=3)
    d.ellipse([cx - 4, y + 0, cx + 4, y + 8], fill=GOLD)


def sc_venezuela(x, y, w, h):
    scene_box(x, y, w, h, (190, 200, 180))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(96, 96, 92))
    for i in range(3):
        tx = x + 12 + i * (w - 24) // 3
        d.rectangle([tx, y + h - 34, tx + 34, y + h - 14], fill=(70, 90, 120), outline=INK)
        d.ellipse([tx + 4, y + h - 16, tx + 12, y + h - 8], fill=INK)
        d.ellipse([tx + 22, y + h - 16, tx + 30, y + h - 8], fill=INK)
    for sx, sy in [(0.3, 0.3), (0.55, 0.2), (0.75, 0.35)]:
        px, py = x + w * sx, y + h * sy
        d.ellipse([px - 5, py - 5, px + 5, py + 5], fill=(120, 116, 108), outline=INK)


def sc_greece(x, y, w, h):
    scene_box(x, y, w, h, (176, 188, 200))
    sx, sy = x + w * 0.32, y + 10
    d.rectangle([sx, sy, sx + w * 0.36, y + h - 10], fill=(60, 66, 80), outline=INK, width=3)
    for i in range(3):
        ly = sy + 12 + i * 16
        d.line([(sx + 8, ly), (sx + w * 0.36 - 8, ly)], fill=(150, 200, 150), width=3)
    lx, ly = x + w * 0.68, y + h * 0.42
    d.arc([lx - 12, ly - 16, lx + 12, ly + 10], 180, 360, fill=GOLD, width=5)
    d.rectangle([lx - 14, ly, lx + 14, ly + 22], fill=GOLD, outline=INK, width=2)


def sc_chelsea(x, y, w, h):
    scene_box(x, y, w, h, (140, 180, 150))
    d.ellipse([x + 14, y + 10, x + w - 14, y + h - 8], fill=(70, 140, 84), outline=(255, 255, 255), width=3)
    d.ellipse([x + w * 0.38, y + h * 0.3, x + w * 0.62, y + h * 0.72], outline=(255, 255, 255), width=3)
    d.line([(x + w * 0.5, y + 12), (x + w * 0.5, y + h - 10)], fill=(255, 255, 255), width=3)
    d.ellipse([x + w * 0.62, y + h * 0.55, x + w * 0.72, y + h * 0.75], fill=(255, 255, 255), outline=INK, width=2)


def sc_f1(x, y, w, h):
    scene_box(x, y, w, h, (170, 195, 220))
    d.rectangle([x, y + h - 12, x + w, y + h], fill=(70, 70, 76))
    cy = y + h - 26
    d.polygon([(x + 18, cy), (x + w * 0.4, cy - 12), (x + w * 0.62, cy - 12),
               (x + w - 20, cy)], fill=(36, 70, 160))
    d.rectangle([x + w - 30, cy - 16, x + w - 18, cy], fill=RED)
    for wx in (x + w * 0.28, x + w * 0.72):
        d.ellipse([wx - 11, cy - 6, wx + 11, cy + 14], fill=INK)
        d.ellipse([wx - 4, cy + 1, wx + 4, cy + 7], fill=(200, 200, 200))
    fx = x + 14
    d.line([(fx, y + 6), (fx, y + h - 14)], fill=INK, width=3)
    for r in range(2):
        for c in range(3):
            fill = INK if (r + c) % 2 == 0 else (255, 255, 255)
            d.rectangle([fx + c * 9, y + 6 + r * 9, fx + c * 9 + 9, y + 15 + r * 9], fill=fill)


def sc_nauru(x, y, w, h):
    scene_box(x, y, w, h, (150, 195, 220))
    d.rectangle([x, y + h - 16, x + w, y + h], fill=SEA)
    d.polygon([(x + 12, y + h - 14), (x + w * 0.45, y + h - 40), (x + w * 0.7, y + h - 14)], fill=SAND)
    d.line([(x + w * 0.45, y + h - 38), (x + w * 0.45, y + h - 58)], fill=(90, 70, 40), width=4)
    for ang in (-30, -12, 8, 26):
        import math
        ex = x + w * 0.45 + 20 * math.cos(math.radians(ang - 90))
        ey = y + h - 58 + 14 * math.sin(math.radians(ang - 90))
        d.line([(x + w * 0.45, y + h - 58), (ex, ey)], fill=GREEN, width=4)
    tx = x + w * 0.8
    d.rectangle([tx - 6, y + 4, tx + 6, y + h - 6], outline=INK, width=3)
    d.rectangle([tx - 6, y + h * 0.55, tx + 6, y + h - 6], fill=(210, 90, 90))


SCENES = {
    "ukraine": sc_ukraine, "pakistan": sc_pakistan, "gaza": sc_gaza,
    "forthood": sc_forthood, "gambia": sc_gambia, "houthi": sc_houthi,
    "iran": sc_iran, "doha": sc_doha, "venezuela": sc_venezuela,
    "greece": sc_greece, "chelsea": sc_chelsea, "f1": sc_f1,
    "nauru": sc_nauru,
}


def draw_scene(name, x, y, w, h):
    """Draw a scene on its own tile so shapes clip to the scene band."""
    global d
    tile = Image.new("RGB", (int(w), int(h)), PAPER)
    outer = d
    d = ImageDraw.Draw(tile)
    SCENES[name](0, 0, w, h)
    d = outer
    img.paste(tile, (int(x), int(y)))
    d.rectangle([x, y, x + w, y + h], outline=LINE)


# ---------- story data (locked digest facts, page wording) ----------

NUMBERS = [
    ("12", "killed in Ukraine", 1),
    ("8", "hostages, Reko Diq", 2),
    ("1961", "last US execution", 4),
    ("1.14m", "Gambia voters", 5),
    ("5", "tankers claimed hit", 7),
    ("3-0", "Chelsea v Liverpool", 11),
]

HEROES = [
    dict(n=1, place="UKRAINE · WAR", figure="12 KILLED", scene="ukraine",
         head="At least 12 killed across Ukraine",
         body="123 drones, 25 cruise missiles; ballistics hit Kyiv and Kaniv.",
         why="WHY: full-day toll replaces morning 2.",
         src="Reuters · Kyiv Post", status="CONFIRMED"),
    dict(n=2, place="PAKISTAN · ATTACK", figure="16 DEAD", scene="pakistan",
         head="Reko Diq siege ends: 16 dead",
         body="8 hostages and 1 soldier killed; all 7 attackers dead.",
         why="WHY: Barrick halted the mine Saturday.",
         src="Al Jazeera", status="CONFIRMED"),
    dict(n=3, place="GAZA · HUMANITARIAN", figure="12 CAMPS FLOODED", scene="gaza",
         head="Storms flood 12 Gaza camps",
         body="4,000+ affected; WHO counts 570 meningitis cases, 3 deaths.",
         why="WHY: 1.4m people — 65% — live in tents.",
         src="Al Jazeera · WHO", status="REPORTED"),
]

MEDIUMS = [
    dict(n=4, place="US · JUSTICE", figure="SINCE 1961", scene="forthood",
         head="Fort Hood gunman executed",
         body="First since 1961; firing squad 1:17 p.m.",
         src="AP · CNN", status="CONFIRMED"),
    dict(n=5, place="GAMBIA · ELECTION", figure="1.14m VOTERS", scene="gambia",
         head="Gambia counts marble votes",
         body="Barrow seeks third term; results Sunday.",
         src="Al Jazeera · IEC", status="OFFICIAL"),
    dict(n=6, place="SAUDI · YEMEN WAR", figure="NO CASUALTIES", scene="houthi",
         head="Houthi missile hits port",
         body="Farasan pier damaged; no casualties.",
         src="Gulf News · AP", status="REPORTED"),
    dict(n=7, place="IRAN · GULF WAR", figure="5 CLAIMED", scene="iran",
         head="Iran says 5 tankers exploded",
         body="IRGC claim; AP could not verify it.",
         src="Gulf News", status="CLAIM"),
    dict(n=8, place="QATAR · DIPLOMACY", figure="24TH FORUM", scene="doha",
         head="Doha urges negotiated deal",
         body="Araghchi met Saudi foreign minister.",
         src="Al Jazeera · AA", status="OFFICIAL"),
    dict(n=9, place="VENEZUELA · POLITICS", figure="NO INJURIES", scene="venezuela",
         head="Stones thrown at Machado convoy",
         body="No injuries; González joined pilgrimage.",
         src="Reuters", status="CONFIRMED"),
    dict(n=10, place="GREECE · CYBER", figure="SITE DOWN", scene="greece",
         head="Tax site down after cyberattack",
         body="myAADE offline; NK link unproven.",
         src="Greek media", status="REPORTED"),
    dict(n=11, place="ENGLAND · SPORT", figure="3-0", scene="chelsea",
         head="Chelsea beat Liverpool 3-0",
         body="Scorers: Caicedo, Emegha, Estêvão.",
         src="Reuters · Al Jazeera", status="CONFIRMED"),
    dict(n=12, place="UAE · F1", figure="1:23.956", scene="f1",
         head="Hadjar takes maiden pole",
         body="1:23.956; Antonelli second, race Sunday.",
         src="F1 · FIA", status="CONFIRMED"),
    dict(n=13, place="NAURU · HEALTH", figure="48H TEST", scene="nauru",
         head="Nauru orders HIV tests",
         body="Rule began 1 Dec; reported Saturday.",
         src="AFP", status="REPORTED"),
]

BRIEFS = [
    (14, "UKRAINE Power cuts round the clock — Ukrenergo"),
    (15, "UKRAINE Attacks in 13 regions — PM Koretskyi"),
    (16, "PAKISTAN Barrick suspends Reko Diq — Al Jazeera"),
    (17, "LEBANON 29 ISF hurt by grenades — Reuters"),
    (18, "INDIA SpiceJet halts flights to 10 Dec — SpiceJet"),
    (19, "US MARKETS Bitcoin closes $45,028 — CoinDesk"),
    (20, "CHESS Sindarov leads 5.5-3.5, rest day — FIDE"),
    (21, "ITALY Meloni at Atreju rally, Rome — scheduled"),
    (22, "HORMUZ F-16 crash cause disputed — ISW"),
    (23, "YEMEN Houthis threaten Riyadh landmarks — reported"),
    (24, "HORMUZ Desh Viraat struck, 33 crew safe — India"),
    (25, "GAZA Hospital arrivals eightfold — health ministry"),
    (26, "GAMBIA Count from 21:00 GMT — IEC"),
    (27, "F1 Russell 3rd, Verstappen 4th — FIA"),
    (28, "ENGLAND Chelsea second win in 4 days — Reuters"),
    (29, "DOHA Saudi-Iran ministers meet — AA"),
]

EXCLUDED = ("WMO El Niño statement (3 Dec) · Sydney 40C peak (4 Dec) · "
            "KwaZulu-Natal gales (4 Dec) · Beirut 3-soldier attack (4 Dec) · "
            "Kim-Xi Beijing meeting (1-3 Dec) · Nepal flood toll (August)")

assert len(HEROES) + len(MEDIUMS) + len(BRIEFS) == 29
assert len(HEROES) + len(MEDIUMS) == 13  # drawn scenes

M = 24          # margin
CW = W - 2 * M  # content width 976


# ---------- top strip + masthead ----------

d.rectangle([0, 0, W, 30], fill=NAVY)
one_line(M, 7, "THE WORLD IN ONE DAY", SANS_B, 15, 300, (255, 255, 255))
one_line(W - M, 8, "29 DATED STORIES · 6 CONTINENTS · 13 DRAWN SCENES · EVERY ITEM SOURCED",
         SANS_B, 12, 640, GOLD, anchor_left=False)

one_line(M, 38, "Saturday 5 December 2026", SERIF_B, 58, 660, INK)
dcx = 716
d.rectangle([dcx, 40, W - M, 116], fill=RED)
f_dc, dc_lines = fit_lines("Every story on this page happened or was first reported on Sat 5 Dec 2026",
                           SANS_B, 15, W - M - dcx - 20, 3, 12)
draw_lines(dcx + 10, 48, dc_lines, f_dc, (255, 255, 255), 19)
d.line([(M, 122), (W - M, 122)], fill=INK, width=3)

one_line(M, 128, "Russian attacks kill at least 12 in Ukraine · Pakistan mine siege ends · "
                 "Fort Hood gunman executed · The Gambia counts · Chelsea 3-0 Liverpool",
         SERIF, 16, CW, INK, minsize=13)

# ---------- Saturday in numbers ----------

ny = 154
d.rectangle([M, ny, W - M, ny + 52], fill=(238, 231, 214), outline=LINE)
one_line(M + 10, ny + 4, "SATURDAY IN NUMBERS", SANS_B, 11, 220, RED)
colw = CW / 6
for i, (num, label, ref) in enumerate(NUMBERS):
    cx = M + i * colw
    if i:
        d.line([(cx, ny + 18), (cx, ny + 48)], fill=LINE, width=1)
    f_num = font(SERIF_B, 24)
    d.text((cx + 10, ny + 17), num, font=f_num, fill=NAVY)
    f_ref = font(SANS_B, 11)
    d.text((cx + 10 + tw(num, f_num) + 3, ny + 19), str(ref), font=f_ref, fill=RED)
    one_line(cx + 10, ny + 41, label, SANS, 10, colw - 16, MUTED, minsize=8)

# ---------- heroes ----------

hy = 214
hcol = (CW - 24) / 3
for i, s in enumerate(HEROES):
    x = M + i * (hcol + 12)
    d.rectangle([x, hy, x + hcol, hy + 240], fill=CARD, outline=LINE)
    draw_scene(s["scene"], x + 6, hy + 6, hcol - 12, 62)
    chip(x + 8, hy + 72, s["figure"], RED, size=13)
    one_line(x + 8, hy + 97, f"{s['n']}  {s['place']}", SANS_B, 13, hcol - 16, NAVY)
    f_h, h_lines = fit_lines(s["head"], SERIF_B, 30, hcol - 16, 2, 24)
    y = draw_lines(x + 8, hy + 112, h_lines, f_h, INK, 29)
    f_b, b_lines = fit_lines(s["body"], SANS, 15, hcol - 16, 2, 12)
    y = draw_lines(x + 8, y + 1, b_lines, f_b, INK, 15)
    one_line(x + 8, y + 1, s["why"], SANS, 13, hcol - 16, MUTED, minsize=11)
    one_line(x + 8, hy + 222, f"5 Dec · {s['src']}", SANS, 12, hcol - 120, MUTED)
    status_chip(x + hcol - 8 - tw(s["status"], font(SANS_B, 11)) - 14, hy + 219, s["status"])

# ---------- mediums ----------

my = 462
mcol = (CW - 48) / 5
for i, s in enumerate(MEDIUMS):
    row, col = divmod(i, 5)
    x = M + col * (mcol + 12)
    y = my + row * 146
    d.rectangle([x, y, x + mcol, y + 140], fill=CARD, outline=LINE)
    draw_scene(s["scene"], x + 5, y + 5, mcol - 10, 26)
    one_line(x + 7, y + 35, f"{s['n']} {s['place']}", SANS_B, 11, mcol - 14, NAVY, minsize=9)
    f_h, h_lines = fit_lines(s["head"], SANS_B, 22, mcol - 14, 2, 17)
    yy = draw_lines(x + 7, y + 49, h_lines, f_h, INK, 22)
    f_b, b_lines = fit_lines(s["body"], SANS, 12, mcol - 14, 2, 10)
    yy = draw_lines(x + 7, yy + 1, b_lines, f_b, INK, 14)
    one_line(x + 7, y + 123, s["src"], SANS, 10, mcol - 84, MUTED, minsize=8)
    status_chip(x + mcol - 7 - tw(s["status"], font(SANS_B, 11)) - 14, y + 119, s["status"])

# ---------- pin map + briefs ----------

by = 762
mapw = 330
d.rectangle([M, by, M + mapw, by + 176], fill=(238, 231, 214), outline=LINE)
one_line(M + 10, by + 6, "WHERE SATURDAY HAPPENED", SANS_B, 13, mapw - 20, NAVY)
CONTINENTS = [
    [(30, 30), (95, 18), (120, 45), (100, 78), (60, 88), (34, 66)],          # N America
    [(88, 96), (118, 92), (126, 122), (104, 152), (88, 128)],               # S America
    [(150, 26), (190, 20), (198, 48), (168, 58), (148, 46)],                # Europe
    [(158, 62), (196, 58), (206, 96), (182, 128), (162, 100)],              # Africa
    [(200, 24), (282, 16), (306, 44), (268, 74), (216, 66), (198, 44)],     # Asia
    [(262, 108), (300, 102), (306, 128), (272, 136)],                       # Oceania
]
for poly in CONTINENTS:
    d.polygon([(M + 8 + px, by + 26 + py) for px, py in poly],
              fill=(214, 200, 164), outline=(150, 138, 108))
PINS = {1: (196, 34), 2: (238, 52), 3: (206, 52), 4: (70, 44), 5: (150, 84),
        6: (216, 60), 7: (228, 48), 8: (222, 56), 9: (102, 108), 10: (182, 44),
        11: (158, 30), 12: (224, 62), 13: (292, 118)}
for n, (px, py) in PINS.items():
    cx, cy = M + 8 + px, by + 26 + py
    d.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=RED, outline=(255, 255, 255), width=2)
    f_pin = font(SANS_B, 10)
    d.text((cx - tw(str(n), f_pin) / 2, cy - 6), str(n), font=f_pin, fill=(255, 255, 255))
one_line(M + 10, by + 156, "Pins match stories 1-13 · 6 continents", SANS, 12, mapw - 20, MUTED)

ax = M + mapw + 12
aw = W - M - ax
d.rectangle([ax, by, W - M, by + 176], fill=NAVY)
one_line(ax + 12, by + 7, "ALSO ON SATURDAY 5 DECEMBER", SANS_B, 14, aw - 24, GOLD)
bcol = (aw - 36) / 2
for i, (n, text) in enumerate(BRIEFS):
    col, row = divmod(i, 8)
    x = ax + 12 + col * (bcol + 12)
    y = by + 30 + row * 18
    f_br, br_lines = fit_lines(f"{n} {text}", SANS, 12, bcol, 1, 9)
    d.text((x, y), br_lines[0], font=f_br, fill=(255, 255, 255))

# ---------- date check + footer ----------

dy = 946
d.rectangle([M, dy, W - M, dy + 36], fill=RED)
f_ex, ex_lines = fit_lines("DATE CHECK — NOT 5 DECEMBER, SO LEFT OUT:  " + EXCLUDED,
                           SANS_B, 12, CW - 20, 2, 10)
draw_lines(M + 10, dy + 5, ex_lines, f_ex, (255, 255, 255), 15)

one_line(M, 990, "All 29 stories occurred or broke on Saturday 5 December 2026 (any time zone)",
         SANS_B, 13, 560, INK)
one_line(W - M, 991, "CONFIRMED 2+ outlets · OFFICIAL agency/data · REPORTED one outlet · CLAIM unverified",
         SANS, 11, 460, MUTED, anchor_left=False, minsize=9)

img.save("entry.png", format="PNG")
print("rendered entry.png", img.size)
