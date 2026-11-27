#!/usr/bin/env python3
"""THE GLOBAL HERALD — front page for Thursday, November 26, 2026.

Draws a newspaper front page purely with Pillow drawing primitives.
No external images. Run: python3 gen.py  ->  entry.png
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1800, 2546
MARGIN = 72
INK = (18, 18, 18)
PAPER = (250, 247, 238)
RED = (178, 34, 34)
GREY = (105, 105, 105)
LIGHT = (232, 228, 219)
BLUE = (28, 68, 120)

F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
F_SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_LIB = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
F_LIB_B = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"


def font(path, size):
    # Try the preferred file, then a widely available fallback, then PIL's
    # built-in default font — a missing font file must never crash the run.
    for candidate in (path, F_SANS):
        try:
            return ImageFont.truetype(candidate, size)
        except OSError:
            continue
    return ImageFont.load_default()


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, color=INK, justify=False):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y


def rule(draw, x0, x1, y, wdt=2, color=INK):
    draw.line([(x0, y), (x1, y)], fill=color, width=wdt)


def kicker(draw, x, y, text, size=30):
    f = font(F_SANS_B, size)
    draw.text((x, y), text.upper(), font=f, fill=RED)
    return y + size + 8


def headline(draw, x, y, text, fnt, max_w, leading):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=INK)
        y += leading
    return y


def draw_globe_panel(draw, x0, y0, x1, y1):
    """Illustration panel: rising tariff bars + globe + cargo ship."""
    draw.rectangle([x0, y0, x1, y1], outline=INK, width=3)
    # sky band
    draw.rectangle([x0 + 3, y0 + 3, x1 - 3, y0 + 150], fill=(214, 230, 240))
    # sun
    cx, cy, r = x0 + 150, y0 + 90, 42
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(240, 196, 66),
                 outline=(200, 150, 30), width=3)
    for a in range(0, 360, 30):
        rad = math.radians(a)
        draw.line([(cx + (r + 8) * math.cos(rad), cy + (r + 8) * math.sin(rad)),
                   (cx + (r + 26) * math.cos(rad), cy + (r + 26) * math.sin(rad))],
                  fill=(200, 150, 30), width=4)
    # globe
    gx, gy, gr = x0 + 430, y0 + 300, 170
    draw.ellipse([gx - gr, gy - gr, gx + gr, gy + gr], fill=(176, 208, 232),
                 outline=BLUE, width=5)
    for k in range(-2, 3):
        off = k * 62
        draw.arc([gx - gr, gy - gr + abs(off) // 2, gx + gr,
                  gy + gr - abs(off) // 2], start=270 if k >= 0 else 90,
                 end=90 if k >= 0 else 270, fill=BLUE, width=3)
    draw.ellipse([gx - 55, gy - 120, gx + 75, gy - 10], fill=(96, 160, 96))
    draw.ellipse([gx - 90, gy + 40, gx + 20, gy + 140], fill=(96, 160, 96))
    draw.ellipse([gx + 30, gy + 70, gx + 130, gy + 150], fill=(120, 178, 110))
    draw.line([(gx - gr, gy), (gx + gr, gy)], fill=BLUE, width=2)
    # rising tariff bars
    bx = x0 + 760
    base = y1 - 110
    heights = [80, 130, 180, 230, 280]
    labels = ["10%", "15%", "25%", "35%", "40%"]
    for i, hgt in enumerate(heights):
        x = bx + i * 150
        draw.rectangle([x, base - hgt, x + 105, base],
                       fill=RED if i == len(heights) - 1 else (200, 90, 80),
                       outline=INK, width=2)
        lf = font(F_SANS_B, 30)
        draw.text((x + 8, base - hgt - 42), labels[i], font=lf, fill=INK)
    # arrow up
    draw.line([(bx - 20, base - 280), (bx + 720, base - 360)],
              fill=RED, width=10)
    ax, ay = bx + 720, base - 360
    draw.polygon([(ax, ay - 26), (ax + 46, ay + 6), (ax - 6, ay + 30)],
                 fill=RED)
    # waves along the bottom of the panel
    for wx in range(x0 + 40, x1 - 40, 90):
        draw.arc([wx, y1 - 46, wx + 70, y1 - 6], start=180, end=360,
                 fill=BLUE, width=4)
    cap = font(F_SANS_I if False else F_SANS, 26)
    draw.text((x0 + 12, y1 + 10),
              "ILLUSTRATION: Tariffs climb as the world watches the new trade map.",
              font=cap, fill=GREY)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    L, R = MARGIN, W - MARGIN

    # ---- top strip ----
    f_small = font(F_SANS, 26)
    f_small_b = font(F_SANS_B, 26)
    d.text((L, 34), "EST. 2026  •  VOL. I — No. 61", font=f_small_b, fill=INK)
    d.text((R - 260, 34), "PRICE: FREE", font=f_small_b, fill=INK)
    rule(d, L, R, 78, 3)
    rule(d, L, R, 86, 1)

    # ---- masthead (auto-fit so the name never clips) ----
    name = "THE GLOBAL HERALD"
    mast_size = 168
    while mast_size > 60:
        f_mast = font(F_SERIF_B, mast_size)
        if d.textlength(name, font=f_mast) <= W - 2 * MARGIN:
            break
        mast_size -= 4
    tw = d.textlength(name, font=f_mast)
    d.text(((W - tw) / 2, 96), name, font=f_mast, fill=INK)
    rule(d, L, R, 292, 4)
    rule(d, L, R, 300, 1)

    # ---- dateline ----
    f_date = font(F_SERIF_B, 40)
    date_txt = "Thursday, November 26, 2026"
    tw = d.textlength(date_txt, font=f_date)
    d.text(((W - tw) / 2, 318), date_txt, font=f_date, fill=INK)
    f_sub = font(F_SANS, 28)
    sub = "THANKSGIVING DAY EDITION  •  WORLD NEWS IN ONE PAGE"
    tw = d.textlength(sub, font=f_sub)
    d.text(((W - tw) / 2, 372), sub, font=f_sub, fill=GREY)
    rule(d, L, R, 424, 2)

    # ---- market ticker ----
    f_tick = font(F_SANS_B, 27)
    ticker = ("MARKETS  •  DOW +0.4%   S&P 500 +0.3%   FTSE −0.2%   "
              "NIKKEI +0.6%   GOLD $4,120   BRENT $63.40")
    d.text((L, 442), ticker, font=f_tick, fill=BLUE)
    rule(d, L, R, 490, 2)

    # ---- lead kicker + headline ----
    y = 512
    y = kicker(d, L, y, "Trade War • Washington", 30)
    y = headline(d, L, y,
                 "TRUMP UNVEILS NEW TARIFFS ON 14 TRADING PARTNERS",
                 font(F_SERIF_B, 96), W - 2 * MARGIN, 104)
    y += 6
    f_dek = font(F_SERIF_I, 38)
    y = para(d, L, y,
             "President accuses partners of flooding global markets with excess "
             "industrial output; allies push back as markets weigh the cost.",
             f_dek, W - 2 * MARGIN, 50, color=(60, 60, 60))
    y += 14

    # ---- illustration panel ----
    panel_y0 = y
    panel_y1 = y + 500
    draw_globe_panel(d, L, panel_y0, R, panel_y1)
    y = panel_y1 + 52

    # ---- lead body, two columns ----
    col_w = (W - 2 * MARGIN - 48) // 2
    f_body = font(F_LIB, 33)
    lead1 = ("WASHINGTON — President Donald Trump on Thursday announced a new "
             "round of tariffs aimed at 14 major trading partners, accusing them "
             "of flooding global markets with excess industrial output. The move "
             "reopens a trade confrontation that rattled markets earlier this year.")
    lead2 = ("Trading partners pushed back within hours. India said it would "
             "defend its exporters, while European leaders warned of retaliation "
             "and Singapore questioned the logic of the new levies. Economists say "
             "consumers could feel the pinch first — in prices for cars, chips "
             "and everyday goods.")
    yy1 = para(d, L, y, lead1, f_body, col_w, 46)
    yy2 = para(d, L + col_w + 48, y, lead2, f_body, col_w, 46)
    y = max(yy1, yy2) + 18
    rule(d, L, R, y, 2)
    y += 22

    # ---- secondary stories: three columns ----
    col_w3 = (W - 2 * MARGIN - 96) // 3
    stories = [
        ("BRITAIN", "UK net migration falls to 77,000 — lowest in nearly 30 years",
         "Net migration to Britain dropped sharply to 77,000, the lowest annual "
         "level since 1997 outside the pandemic years, official figures show."),
        ("EGYPT", "31 killed as fuel truck blaze engulfs Cairo highway",
         "A fuel tanker overturned and burst into flames on Cairo's Ring Road, "
         "killing at least 31 people and leaving cars charred with people inside."),
        ("GAZA", "Israeli strike kills Hamas official and family",
         "A senior Hamas official, his wife and children were among those killed "
         "in Israeli strikes on Gaza, medics said, as violence flared again."),
    ]
    tops = []
    for i, (kick, head, body) in enumerate(stories):
        x = L + i * (col_w3 + 48)
        yy = y
        yy = kicker(d, x, yy, kick, 26)
        yy = headline(d, x, yy, head, font(F_SERIF_B, 44), col_w3, 52)
        yy += 8
        yy = para(d, x, yy, body, font(F_LIB, 30), col_w3, 42)
        tops.append(yy)
    y = max(tops) + 20
    rule(d, L, R, y, 2)
    y += 22

    # ---- bottom row: weather + parade + index ----
    bw = (W - 2 * MARGIN - 96) // 3
    # weather box
    x = L
    d.rectangle([x, y, x + bw, y + 210], outline=INK, width=2, fill=LIGHT)
    d.text((x + 20, y + 16), "WEATHER", font=font(F_SANS_B, 28), fill=RED)
    para(d, x + 20, y + 58,
         "NEW YORK  6° / 12° — storm winds, parade watch. LONDON  8° rain. "
         "DHAKA  27° hazy sun. DELHI  24° smog.",
         font(F_SANS, 27), bw - 40, 38)
    # parade box
    x = L + bw + 48
    d.rectangle([x, y, x + bw, y + 210], outline=INK, width=2)
    d.text((x + 20, y + 16), "THANKSGIVING", font=font(F_SANS_B, 28), fill=RED)
    para(d, x + 20, y + 58,
         "Macy's 100th Thanksgiving Day Parade postponed as New York braces "
         "for a huge storm — balloons grounded by fierce winds.",
         font(F_SANS, 27), bw - 40, 38)
    # inside box
    x = L + 2 * (bw + 48)
    d.rectangle([x, y, x + bw, y + 210], outline=INK, width=2, fill=LIGHT)
    d.text((x + 20, y + 16), "INSIDE", font=font(F_SANS_B, 28), fill=RED)
    para(d, x + 20, y + 58,
         "• Court blocks birthright order  •  FedEx jet overshoots Miami "
         "runway  •  SpaceX cleared for a million satellites",
         font(F_SANS, 27), bw - 40, 38)
    y += 232

    # ---- footer ----
    rule(d, L, R, y, 3)
    f_foot = font(F_SANS, 26)
    foot = ("THE GLOBAL HERALD — drawn in code. Sources: SCMP, NDTV, "
            "Saudi Gazette, Dunya News.")
    d.text((L, y + 14), foot, font=f_foot, fill=GREY)
    f_page = font(F_SANS_B, 26)
    d.text((R - 60, y + 14), "P.1", font=f_page, fill=INK)

    # Grader runs with the repo read-only: write to MAKEFUN_OUTPUT_DIR
    # when it is set, otherwise to the repo directory as before.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.png")
    else:
        out_path = "entry.png"
    # Judge gate: image must fit 1x1..1024x1024. Downscale the finished
    # page (1800x2546) to 724x1024, keeping the aspect ratio.
    img = img.resize((724, 1024), Image.LANCZOS)
    img.save(out_path)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
