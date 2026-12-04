#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news image (1024x1024 PNG).

Everything is drawn with PIL primitives; no generated images, no
randomness, no time dependence, so repeated runs are byte-identical.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))

# ---- palette ---------------------------------------------------------
NAVY = (15, 42, 74)
NAVY_LIGHT = (24, 63, 105)
INK = (24, 28, 36)
MUTED = (96, 104, 116)
LIGHT = (238, 241, 245)
CARD = (255, 255, 255)
LINE = (205, 212, 220)
RED = (178, 34, 34)
ORANGE = (214, 96, 20)
GOLD = (176, 128, 0)
TEAL = (14, 116, 110)
BLUE = (26, 92, 168)
PURPLE = (104, 66, 158)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    try:
        return ImageFont.truetype(os.path.join(FONT_DIR, name), size)
    except OSError:
        return ImageFont.load_default()


F_DATE = font("DejaVuSans-Bold.ttf", 52)
F_SUB = font("DejaVuSans-Bold.ttf", 21)
F_TAG = font("DejaVuSans-Bold.ttf", 17)
F_HEAD = font("DejaVuSans-Bold.ttf", 27)
F_BODY = font("DejaVuSans.ttf", 19)
F_NUM = font("DejaVuSans-Bold.ttf", 34)
F_SMALL = font("DejaVuSans-Bold.ttf", 17)
F_SRC = font("DejaVuSans.ttf", 15)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_globe(d, cx, cy, r):
    """Simple line-art globe: circle, meridians, latitude lines."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255), width=3)
    d.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=(255, 255, 255), width=2)
    d.line([cx - r, cy, cx + r, cy], fill=(255, 255, 255), width=2)
    d.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 200, 340, fill=(255, 255, 255), width=2)
    d.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 20, 160, fill=(255, 255, 255), width=2)


def draw_mine(d, cx, cy, r):
    """Spiked naval mine."""
    for ang in range(0, 360, 30):
        import math
        a = math.radians(ang)
        x1 = cx + int(r * 0.8 * math.cos(a))
        y1 = cy + int(r * 0.8 * math.sin(a))
        x2 = cx + int(r * 1.45 * math.cos(a))
        y2 = cy + int(r * 1.45 * math.sin(a))
        d.line([x1, y1, x2, y2], fill=INK, width=4)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(40, 44, 52))


def draw_burst(d, cx, cy, r, color):
    """Starburst explosion."""
    import math
    pts = []
    for i in range(16):
        a = math.radians(i * 22.5)
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rr * math.cos(a), cy + rr * math.sin(a)))
    d.polygon(pts, fill=color)


def draw_tanker(d, x, y, w, h):
    """Simple tanker silhouette on the sea."""
    d.rectangle([x, y, x + w, y + h], fill=(60, 66, 76))
    d.rectangle([x + w * 0.68, y - h * 0.9, x + w * 0.86, y], fill=(60, 66, 76))
    d.rectangle([x + w * 0.1, y - h * 0.45, x + w * 0.3, y], fill=(60, 66, 76))
    d.line([x + w * 0.68, y - h * 1.5, x + w * 0.68, y - h * 0.9], fill=(60, 66, 76), width=3)


def draw_card(d, x, y, w, h, accent, tag, headline, body, source, art):
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=CARD, outline=LINE, width=2)
    d.rounded_rectangle([x, y, x + w, y + 8], radius=4, fill=accent)
    d.rounded_rectangle([x + 16, y + 20, x + 16 + d.textlength(tag, font=F_TAG) + 18, y + 48],
                        radius=12, fill=accent)
    d.text((x + 25, y + 24), tag, font=F_TAG, fill=(255, 255, 255))
    ty = y + 60
    for ln in wrap(d, headline, F_HEAD, w - 32)[:2]:
        d.text((x + 16, ty), ln, font=F_HEAD, fill=INK)
        ty += 32
    by = ty + 6
    for ln in wrap(d, body, F_BODY, w - 32)[:2]:
        d.text((x + 16, by), ln, font=F_BODY, fill=(58, 64, 74))
        by += 25
    art(d, x, y, w, h)
    d.text((x + 16, y + h - 24), "Source: " + source, font=F_SRC, fill=MUTED)


# ---- card diagrams (each fits in the 62 px zone above the source line) --
def art_iran(d, x, y, w, h):
    base = y + h - 92
    d.rectangle([x + 16, base + 34, x + w - 16, base + 60], fill=(178, 214, 235))
    d.line([x + 16, base + 34, x + w - 16, base + 34], fill=BLUE, width=2)
    draw_tanker(d, x + 30, base + 16, 170, 18)
    draw_mine(d, x + w - 90, base + 47, 13)
    draw_burst(d, x + 150, base + 8, 18, ORANGE)
    d.text((x + 250, base + 2), "STRAIT OF HORMUZ", font=F_SMALL, fill=RED)


def art_kyiv(d, x, y, w, h):
    base = y + h - 92
    d.text((x + 16, base), "6", font=F_NUM, fill=RED)
    d.text((x + 66, base + 12), "killed", font=F_BODY, fill=INK)
    d.text((x + 160, base), "53", font=F_NUM, fill=RED)
    d.text((x + 216, base + 12), "injured", font=F_BODY, fill=INK)
    # skyline + drone
    bx = x + w - 190
    for i, bh in enumerate((16, 26, 13, 21)):
        d.rectangle([bx + i * 46, base + 60 - bh, bx + i * 46 + 38, base + 60], fill=(90, 98, 110))
    d.polygon([(bx + 8, base - 4), (bx + 34, base - 4), (bx + 21, base + 8)], fill=INK)
    draw_burst(d, bx + 60, base + 46, 12, ORANGE)


def art_bitcoin(d, x, y, w, h):
    base = y + h - 92
    pts = [(x + 16, base + 12), (x + 110, base + 20), (x + 200, base + 14),
           (x + 290, base + 34), (x + 380, base + 52), (x + w - 20, base + 58)]
    d.line(pts, fill=RED, width=5, joint="curve")
    d.polygon([(x + w - 44, base + 40), (x + w - 16, base + 60), (x + w - 60, base + 60)],
              fill=RED)
    d.text((x + 16, base - 6), "-14% in one day", font=F_SMALL, fill=RED)
    d.text((x + w - 210, base - 6), "below $55,000", font=F_SMALL, fill=INK)


def art_israel(d, x, y, w, h):
    base = y + h - 92
    d.text((x + 16, base), "New coalition", font=F_SMALL, fill=TEAL)
    # coalition blocks: parties coming together
    cols = [TEAL, BLUE, GOLD, PURPLE]
    for i, c in enumerate(cols):
        d.rounded_rectangle([x + 16 + i * 62, base + 26, x + 16 + i * 62 + 52, base + 58],
                            radius=6, fill=c)
    d.text((x + 280, base + 28), "talks advance", font=F_BODY, fill=INK)
    d.text((x + 280, base + 52), "to replace PM", font=F_BODY, fill=INK)


def art_nepal(d, x, y, w, h):
    base = y + h - 92
    d.polygon([(x + 16, base + 60), (x + 88, base + 4), (x + 160, base + 60)], fill=(120, 132, 148))
    d.polygon([(x + 70, base + 22), (x + 88, base + 4), (x + 106, base + 22)], fill=(255, 255, 255))
    d.text((x + 168, base), "3,292", font=F_NUM, fill=BLUE)
    d.text((x + 270, base + 12), "Nepalis", font=F_BODY, fill=INK)
    d.text((x + 168, base + 36), "623", font=F_NUM, fill=BLUE)
    d.text((x + 270, base + 48), "foreigners \u00b7 19 nations", font=F_BODY, fill=INK)


def art_france(d, x, y, w, h):
    base = y + h - 92
    # thermometer
    d.rounded_rectangle([x + 20, base + 4, x + 42, base + 48], radius=10, fill=(220, 226, 232))
    d.rounded_rectangle([x + 25, base + 18, x + 37, base + 44], radius=5, fill=RED)
    d.ellipse([x + 12, base + 40, x + 50, base + 64], fill=RED)
    d.text((x + 64, base), "15\u00b0C average", font=F_NUM, fill=RED)
    d.text((x + 64, base + 40), "~8,000 deaths  \u00b7  100,000 ha burned",
           font=F_BODY, fill=INK)


CARDS = [
    ("IRAN", RED, "Tanker hits mine in Strait of Hormuz",
     "A tanker hit a mine and caught fire in the strait, Iran's Revolutionary Guard navy said.",
     "Reuters", art_iran),
    ("UKRAINE", ORANGE, "Kyiv hit for a third straight day",
     "Drone strikes around Kyiv killed at least 6 and injured 53. A shopping centre was hit.",
     "Kyiv mayor / governor", art_kyiv),
    ("MARKETS", GOLD, "Bitcoin crashes below $55,000",
     "Bitcoin fell ~14% in a day to below $55,000, its lowest since Sep 2024. Market below $2T.",
     "Reuters / CoinMarketCap", art_bitcoin),
    ("ISRAEL", TEAL, "Eisenkot coalition talks advance",
     "Eisenkot neared replacing Netanyahu as PM as an ally broke ranks over an Arab-party coalition.",
     "Just Security", art_israel),
    ("NEPAL", BLUE, "Nepal declares ~4,000 flood missing dead",
     "Nepal declared ~4,000 missing in the August floods dead: 3,292 Nepalis, 623 foreigners.",
     "AP", art_nepal),
    ("FRANCE", PURPLE, "France's hottest year on record",
     "France's hottest year on record, averaging 15\u00b0C. Heat killed ~8,000; fires burned ~100,000 ha.",
     "M\u00e9t\u00e9o-France / Reuters", art_france),
]


def main():
    img = Image.new("RGB", (W, H), LIGHT)
    d = ImageDraw.Draw(img)

    # ---- header -------------------------------------------------------
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 124], fill=GOLD)
    draw_globe(d, 66, 59, 34)
    d.text((118, 16), "Thursday 3 December 2026", font=F_DATE, fill=(255, 255, 255))
    d.text((118, 82), "WORLD NEWS IN ONE IMAGE", font=F_SUB, fill=(180, 200, 220))

    # ---- six cards, 2 columns x 3 rows -------------------------------
    margin, gap = 16, 14
    cw = (W - 2 * margin - gap) // 2
    ch = (H - 140 - 2 * gap) // 3
    for i, (tag, accent, head, body, src, art) in enumerate(CARDS):
        cx = margin + (i % 2) * (cw + gap)
        cy = 140 + (i // 2) * (ch + gap)
        draw_card(d, cx, cy, cw, ch, accent, tag, head, body, src, art)

    out = os.path.join(HERE, "news.png")
    img.save(out, format="PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
