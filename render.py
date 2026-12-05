#!/usr/bin/env python3
"""Render the 5 December 2026 front page (1024x1024) for news-image-20261205.

One-face newspaper page: masthead, a lead story with a giant toll figure,
four secondary blocks, a warnings band and a ticker. Every number on the
page comes from a headline first reported on 5 December 2026 (any zone);
sources are mapped in the README.
"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
MARGIN = 44
CONTENT_W = W - 2 * MARGIN  # 936

PAPER = (247, 243, 234)
INK = (20, 20, 20)
RED = (179, 32, 44)
GREY = (85, 85, 85)
GOLD = (201, 162, 39)
WHITE = (250, 248, 243)

SERIF_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    box = draw.textbbox((0, 0), s, font=f)
    return box[2] - box[0]


def draw_centered(draw, s, f, y, fill=INK):
    w = text_w(draw, s, f)
    draw.text(((W - w) / 2, y), s, font=f, fill=fill)
    return w


def fit(draw, s, path, size, max_w):
    """Shrink font until the string fits max_w; return (font, width)."""
    f = font(path, size)
    while text_w(draw, s, f) > max_w and size > 18:
        size -= 1
        f = font(path, size)
    return f, text_w(draw, s, f)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- Masthead -------------------------------------------------------
    draw_centered(d, "THE WORLD, TODAY", font(SERIF_B, 74), 26)
    draw_centered(d, "SATURDAY · 5 DECEMBER 2026", font(SANS_B, 40), 116)
    d.rectangle([MARGIN, 172, W - MARGIN, 177], fill=INK)
    d.rectangle([MARGIN, 182, W - MARGIN, 184], fill=INK)

    # ---- Lead: Kyiv overnight ------------------------------------------
    d.text((MARGIN, 202), "KYIV — OVERNIGHT", font=font(SANS_B, 36), fill=RED)
    d.text((MARGIN, 246), "AT LEAST", font=font(SANS_B, 32), fill=INK)
    d.text((40, 278), "2", font=font(SERIF_B, 200), fill=INK)

    lead_x = 196
    lead_w = W - MARGIN - lead_x
    f1, _ = fit(d, "dead as missiles hit Kyiv", SERIF_B, 56, lead_w)
    d.text((lead_x, 292), "dead as missiles hit Kyiv", font=f1, fill=INK)
    f2, _ = fit(d, "a fourth straight day", SERIF_B, 56, lead_w)
    d.text((lead_x, 358), "a fourth straight day", font=f2, fill=INK)
    d.text((lead_x, 434), "12 wounded, incl. two 16-year-olds", font=font(SERIF, 33), fill=INK)
    d.text((MARGIN, 472), "Public broadcaster Suspilne's headquarters damaged; no staff hurt",
           font=font(SERIF, 33), fill=INK)
    d.rectangle([MARGIN, 520, W - MARGIN, 523], fill=INK)

    # ---- Secondary grid (2x2) ------------------------------------------
    blocks = [
        ("NEW YORK", ["Bitcoin sinks below $50,000", "as AI encryption fears rout crypto"],
         "$49,752 Fri · lowest since Aug 2024"),
        ("CLIMATE", ["Strongest El Niño since 1950", "peaks Dec–Jan, WMO warns"],
         "November: first month above +2°C"),
        ("BEIRUT", ["Grenade attack wounds soldiers", "amid Hezbollah protests"],
         "Army investigating · “Friday of Rage”"),
        ("GENEVA", ["Sindarov holds lead after wild", "Game 9 draw with Gukesh"],
         "5.5–3.5 · five games left in title match"),
    ]
    col_x = [MARGIN, 536]
    col_w = 444
    row_y = [532, 684]
    d.line([(512, 532), (512, 824)], fill=INK, width=2)
    d.line([(MARGIN, 678), (W - MARGIN, 678)], fill=INK, width=1)
    for i, (place, lines, fig) in enumerate(blocks):
        x = col_x[i % 2]
        y = row_y[i // 2]
        d.text((x, y), place, font=font(SANS_B, 28), fill=RED)
        for j, line in enumerate(lines):
            f, w = fit(d, line, SERIF_B, 34, col_w)
            assert w <= col_w, (line, w)
            d.text((x, y + 34 + j * 40), line, font=f, fill=INK)
        d.text((x, y + 116), fig, font=font(SANS, 25), fill=GREY)
    d.rectangle([MARGIN, 828, W - MARGIN, 831], fill=INK)

    # ---- Warnings band ---------------------------------------------------
    warn = [
        "GAZA — UN: floodwater threatens 1.4m people living in tents",
        "KYIV — UN: three days of strikes among the most intense since 2022",
    ]
    d.rectangle([MARGIN, 838, W - MARGIN, 922], fill=INK)
    d.text((MARGIN + 16, 844), "WARNINGS", font=font(SANS_B, 22), fill=GOLD)
    for j, line in enumerate(warn):
        f, w = fit(d, line, SANS_B, 24, CONTENT_W - 32)
        assert w <= CONTENT_W - 32, (line, w)
        d.text((MARGIN + 16, 870 + j * 24), line, font=f, fill=WHITE)

    # ---- Ticker ----------------------------------------------------------
    ticker = [
        "NEW DELHI — SpiceJet pauses scheduled flights 5–10 Dec; charters continue",
        "BEIJING — Kim concludes first state visit to China in 44 years",
        "KANO — 45th FEPSGA Games open today; 8,000+ expected (scheduled)",
        "BEIJING — Short-course swimming worlds enter final weekend, 1–6 Dec",
    ]
    y = 930
    for line in ticker:
        f, w = fit(d, line, SANS, 23, CONTENT_W)
        assert w <= CONTENT_W, (line, w)
        d.text((MARGIN, y), line, font=f, fill=INK)
        y += 22

    img.save("entry.png", format="PNG", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
