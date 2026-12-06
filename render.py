#!/usr/bin/env python3
"""Render THE SUNDAY GLOBE — a one-page newspaper front page summing up
world news of Sunday 6 December 2026. Draws entry.png (1024x1024, under
1 MiB) with PIL.

Page plan, top to bottom:
  masthead (title, date, schematic world map with per-region story counts)
  hero: the Jikeng tunnel fire in Fujian, with a drawn tunnel, truck and
  flames illustration
  feature row: Reko Diq hostages / Hormuz F-16 / Fort Hood execution /
  Hamas military chief killed
  grid: 6 rows x 5 columns of short stories from every continent
  "also today" ticker strip + sources footer
31 stories in total (lead + 4 features + 26 grid cards), all taken from
news reported on 6 December 2026.
"""
import os
import random

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
TARGET = os.path.join(BASE, "entry.png")

PAGE_W, PAGE_H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
GREY = (74, 74, 74)
RED = (163, 22, 33)
NIGHT = (26, 30, 48)
GOLD = (214, 178, 44)
SKY = (29, 78, 158)
TEAL = (14, 110, 110)
OCHRE = (140, 90, 0)
WINE = (176, 58, 46)
CARD = (255, 253, 247)
CARD_EDGE = (205, 198, 180)


def load_font(fname, size):
    """Bundled font first, then system paths, then PIL's built-in font."""
    paths = [
        os.path.join(BASE, "fonts", fname),
        os.path.join("/usr/share/fonts/truetype/liberation", fname),
        os.path.join("/usr/share/fonts/truetype/dejavu", fname),
    ]
    for path in paths:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


def serif_b(size):
    return load_font("LiberationSerif-Bold.ttf", size)


def sans_b(size):
    return load_font("LiberationSans-Bold.ttf", size)


def sans(size):
    return load_font("LiberationSans-Regular.ttf", size)


REGION_COLOUR = {
    "EUROPE": SKY,
    "MIDDLE EAST": OCHRE,
    "ASIA": WINE,
    "AMERICAS": TEAL,
    "AFRICA": (120, 72, 20),
    "OCEANIA": (90, 60, 140),
    "MARKETS": (40, 90, 40),
    "SCIENCE": (100, 40, 110),
    "SPORT": (150, 40, 90),
}


def text_wrap(draw, text, fnt, max_w):
    """Greedy word wrap: lines of `text` that fit inside `max_w` pixels."""
    out, cur = [], ""
    for word in text.split(" "):
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def draw_wrapped(draw, x, y, lines, fnt, fill, step):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += step
    return y


# ------------------------------------------------------------------ stories
LEAD = {
    "tag": "CHINA  \u00b7  ASIA  \u2014  LEAD STORY",
    "head": "TUNNEL FIRE KILLS 26 IN FUJIAN",
    "body": ("A truck tyre fire inside the Jikeng tunnel in Fujian province "
             "killed 26 people, in one of China's deadliest road disasters "
             "in years."),
    "fact": "26 killed in Jikeng tunnel  \u00b7  Truck tyre fire  \u00b7  Fujian province",
}

FEATURES = [
    ("ASIA", "Baloch militants storm Reko Diq mine camp",
     "Eight workers were killed and others taken hostage when militants "
     "stormed the Reko Diq copper-gold mine camp in Balochistan."),
    ("MIDDLE EAST", "F-16 down off Oman; Iran says tankers burn",
     "A US Air Force F-16 went down off Oman; the US is checking whether "
     "friendly fire downed it, as Iran says five tankers are on fire."),
    ("AMERICAS", "Hasan executed by firing squad at Fort Hood",
     "Former Army major Nidal Hasan was executed by firing squad at Fort "
     "Hood, Texas \u2014 the first US military execution since 1961."),
    ("MIDDLE EAST", "Israel says Hamas military chief killed",
     "Israel announced it has killed the military chief of Hamas in Gaza."),
]

GRID = [
    ("EUROPE", "Twelve dead in Russian attacks; Kaniv dam hit",
     "Russian attacks hit Ukraine; the Kaniv dam was among the targets."),
    ("AFRICA", "Gambians vote by marble in the drum",
     "Marbles into drums pick the president; Barrow seeks a third term."),
    ("AMERICAS", "US payrolls fell 6,000 in November",
     "US employers cut 6,000 jobs in November."),
    ("OCEANIA", "Australia's under-16 social media ban bites",
     "The ban on social media for under-16s affects 1.5 million accounts."),
    ("ASIA", "Papua death toll rises to 62",
     "The death toll in Papua has risen to 62."),
    ("EUROPE", "Three migrants dead in Channel in two days",
     "Three migrants died in the English Channel in two days."),
    ("OCEANIA", "Surfer killed by shark in New South Wales",
     "A surfer was killed by a shark off the New South Wales coast."),
    ("AFRICA", "Senegal president visits Bargny families",
     "The president visited families after the Bargny tragedy."),
    ("ASIA", "China tested satellite missile interception",
     "Reuters: China tested satellite missile interception in October."),
    ("AMERICAS", "TSMC breaks ground on fifth Arizona fab",
     "TSMC broke ground on a fifth Arizona fab; Trump attended."),
    ("AMERICAS", "Nvidia delays 10-Q over control lapses",
     "Nvidia delayed its 10-Q; it is reviewing Taiwan shipments."),
    ("AMERICAS", "Trump warns of 300% tariffs",
     "Trump warned firms not building in the US could face 300% tariffs."),
    ("MARKETS", "Bitcoin falls below $42,000",
     "Bitcoin fell below $42,000 for the first time in three years."),
    ("MARKETS", "US stocks to trade 23 hours a day",
     "US stocks are set to trade 23 hours a day, five days a week."),
    ("SCIENCE", "Gaia releases 2-billion-star map",
     "ESA's Gaia mission released a landmark map of two billion stars."),
    ("ASIA", "Mehndi joins UNESCO heritage list",
     "Mehndi (henna) joined UNESCO's intangible cultural heritage list."),
    ("SPORT", "Hadjar takes maiden F1 pole in Abu Dhabi",
     "Hadjar's maiden pole, 0.117s ahead of champion Antonelli."),
    ("AMERICAS", "Trump pardons jazz icon Billie Holiday",
     "Trump issued a posthumous pardon for jazz icon Billie Holiday."),
    ("EUROPE", "France halves tourist visas for Russians",
     "France halved the tourist visas granted to Russians."),
    ("MIDDLE EAST", "Houthis threaten Riyadh tower and Aramco",
     "Houthis threatened Riyadh's Al-Faisaliah tower and Aramco HQ."),
    ("MIDDLE EAST", "Hezbollah launches campaign to defend itself",
     "Hezbollah launched a political campaign to defend its existence."),
    ("MIDDLE EAST", "Eisenkot seeks to form government",
     "Eisenkot seeks to form a government before the Sunday deadline."),
    ("ASIA", "ICC witness: Duterte ran Davao police",
     "An ICC witness said Duterte controlled Davao police amid killings."),
    ("AMERICAS", "Chef dies in New York subway attack",
     "A chef died after the attack; a boy of 12 was charged."),
    ("MIDDLE EAST", "Floods swamp Gaza tent camps",
     "Floods swamped tent camps in Gaza."),
    ("EUROPE", "Spy chief: 600,000 Russians killed in Ukraine",
     "UK spy chief: over 600,000 Russian troops killed in Ukraine."),
]

TICKER = ("ALSO TODAY  \u2014  Bitcoin below $42,000 for the first time in three years  "
          "\u00b7  Gaia maps two billion stars  \u00b7  Hadjar's maiden F1 pole in Abu Dhabi  "
          "\u00b7  Mehndi joins UNESCO's heritage list  \u00b7  US stocks to trade 23 hours "
          "a day  \u00b7  Trump pardons Billie Holiday")

FOOTER = ("Sources: Reuters \u00b7 BBC \u00b7 AP \u00b7 AFP \u00b7 Al Jazeera \u2014 every story "
          "reported on Sunday 6 December 2026")


# ------------------------------------------------------------------ drawing
def draw_world_panel(draw, x0, y0, x1, y1):
    """Schematic world map with story counts per region."""
    draw.rectangle([x0, y0, x1, y1], fill=(226, 234, 240), outline=CARD_EDGE)
    draw.text((x0 + 10, y0 + 6), "SIX CONTINENTS \u2014 31 STORIES",
              font=sans_b(11), fill=INK)
    blobs = [
        ("N. AMERICA", 7, TEAL, [(14, 6), (48, 2), (80, 6), (84, 20), (54, 28), (26, 24)]),
        ("S. AMERICA", 0, TEAL, [(60, 32), (84, 30), (88, 50), (72, 60), (58, 44)]),
        ("EUROPE", 4, SKY, [(128, 4), (154, 0), (162, 12), (142, 20), (126, 14)]),
        ("AFRICA", 2, (120, 72, 20), [(128, 26), (158, 24), (168, 40), (154, 56), (136, 50), (126, 36)]),
        ("ASIA", 6, WINE, [(168, 2), (228, 0), (250, 12), (238, 26), (198, 28), (172, 18)]),
        ("OCEANIA", 2, (90, 60, 140), [(232, 38), (256, 36), (262, 48), (240, 52)]),
    ]
    ox, oy = x0 + 8, y0 + 22
    for label, count, colour, poly in blobs:
        pts = [(ox + px, oy + py) for px, py in poly]
        draw.polygon(pts, fill=colour)
        if count:
            cx = sum(p[0] for p in pts) // len(pts)
            cy = sum(p[1] for p in pts) // len(pts)
            draw.ellipse([cx - 9, cy - 9, cx + 9, cy + 9], fill=(255, 255, 255),
                         outline=INK)
            t = str(count)
            tw = draw.textlength(t, font=sans_b(11))
            draw.text((cx - tw / 2, cy - 8), t, font=sans_b(11), fill=INK)
    draw.text((x0 + 8, y0 + 92),
              "N. AMERICA 7  \u00b7  EUROPE 4  \u00b7  MIDEAST 6  \u00b7  ASIA 6  \u00b7  AFRICA 2  \u00b7  OCEANIA 2",
              font=sans(8), fill=GREY)


def draw_tunnel_art(draw, x0, y0, x1, y1):
    """Night tunnel mouth: a truck silhouette in the bore, flames behind it,
    smoke above, road leading out, emergency lights."""
    draw.rectangle([x0, y0, x1, y1], fill=NIGHT)
    rng = random.Random(6122026)
    # stars (top-right, clear of the caption at top-left)
    for _ in range(28):
        sx = rng.randint(x0 + 210, x1 - 4)
        sy = rng.randint(y0 + 4, y0 + 38)
        r = rng.choice([1, 1, 2])
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(200, 206, 224))
    # hillside above the tunnel mouth
    draw.polygon([(x0, y0 + 64), (x0 + 96, y0 + 16), (x1 - 64, y0 + 20),
                  (x1, y0 + 68), (x1, y1), (x0, y1)], fill=(18, 22, 38))
    # tunnel mouth: arched opening
    mx0, mx1 = x0 + 44, x1 - 44
    my0, my1 = y0 + 50, y1 - 34
    draw.rounded_rectangle([mx0, my0, mx1, my1], radius=40,
                           fill=(8, 8, 12), outline=(120, 118, 110), width=6)
    # flames licking out of the bore, behind the truck
    flame_cols = [(255, 120, 20), (255, 170, 40), (255, 210, 80)]
    for i in range(9):
        fx = mx0 + 16 + i * ((mx1 - mx0 - 32) // 8)
        fh = rng.randint(30, 62)
        col = flame_cols[i % 3]
        draw.polygon([(fx - 12, my1), (fx - 4, my1 - fh),
                      (fx + 2, my1 - fh - 12), (fx + 8, my1 - fh),
                      (fx + 14, my1)], fill=col)
    # glow at the base of the fire
    draw.ellipse([mx0 + 6, my1 - 22, mx1 - 6, my1 + 4], fill=(255, 140, 30))
    # truck silhouette in the mouth, ahead of the flames
    tx0, tx1 = mx0 + 34, mx1 - 30
    ty1 = my1 - 6
    draw.rectangle([tx0, ty1 - 30, tx1 - 34, ty1], fill=(26, 26, 32),
                   outline=(110, 110, 120), width=2)
    draw.rectangle([tx1 - 34, ty1 - 22, tx1, ty1], fill=(26, 26, 32),
                   outline=(110, 110, 120), width=2)
    for wx in (tx0 + 16, tx0 + 62, tx1 - 16):
        draw.ellipse([wx - 7, ty1 - 7, wx + 7, ty1 + 7], fill=(8, 8, 10),
                     outline=(140, 140, 150), width=1)
    # smoke curls above the mouth
    for sx, sy, sr in [(mx0 + 34, my0 + 24, 10),
                       (mx0 + 84, my0 + 16, 12),
                       (mx0 + 134, my0 + 26, 9)]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr],
                     fill=(70, 72, 84))
    # road leading out, with lane dashes
    draw.polygon([(mx0 - 30, my1), (mx1 + 30, my1),
                  (x1 - 8, y1 - 4), (x0 + 8, y1 - 4)], fill=(40, 40, 46))
    for i in range(4):
        lx = mx0 + 20 + i * 34
        draw.line([lx, my1 + 6, lx + 12, y1 - 8], fill=(230, 220, 120), width=3)
    # emergency lights on the roadside
    for cx, col in [(x0 + 22, (255, 60, 60)), (x1 - 22, (70, 140, 255))]:
        draw.ellipse([cx - 7, y1 - 22, cx + 7, y1 - 8], fill=col)
    draw.text((x0 + 12, y0 + 8), "FUJIAN  \u00b7  JIKENG TUNNEL",
              font=sans_b(10), fill=(200, 208, 224))
    draw.text((x0 + 12, y0 + 24), "26 KILLED",
              font=sans_b(11), fill=GOLD)


def build():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)
    M = 20
    CW = PAGE_W - 2 * M  # 984 content width

    # ---- masthead ----
    y = 14
    d.text((M, y), "THE SUNDAY GLOBE", font=serif_b(56), fill=INK)
    d.text((M, y + 64), "SUNDAY, 6 DECEMBER 2026", font=sans_b(17), fill=RED)
    d.text((M + 282, y + 65), "31 STORIES  \u00b7  SIX CONTINENTS  \u00b7  ONE DAY, ONE PAGE",
           font=sans(14), fill=GREY)
    draw_world_panel(d, M + 668, y - 2, M + CW, y + 106)
    d.line([M, y + 108, M + CW, y + 108], fill=RED, width=3)
    d.line([M, y + 113, M + CW, y + 113], fill=INK, width=1)

    # ---- hero ----
    hy0, hy1 = 140, 308
    d.rectangle([M, hy0, M + CW, hy1], fill=CARD, outline=CARD_EDGE)
    hx = M + 16
    d.text((hx, hy0 + 10), LEAD["tag"], font=sans_b(12), fill=RED)
    head_lines = text_wrap(d, LEAD["head"], serif_b(32), 606)
    yy = draw_wrapped(d, hx, hy0 + 28, head_lines, serif_b(32), INK, 35)
    body_lines = text_wrap(d, LEAD["body"], sans(15), 606)
    yy = draw_wrapped(d, hx, yy + 4, body_lines, sans(15), INK, 19)
    d.line([hx, yy + 4, hx + 606, yy + 4], fill=CARD_EDGE, width=1)
    d.text((hx, yy + 9), LEAD["fact"], font=sans_b(12), fill=GREY)
    draw_tunnel_art(d, M + CW - 330, hy0, M + CW, hy1)

    # ---- feature row ----
    fy0, fy1 = 320, 452
    fw = (CW - 3 * 10) // 4
    for i, (tag, head, body) in enumerate(FEATURES):
        x0 = M + i * (fw + 10)
        d.rectangle([x0, fy0, x0 + fw, fy1], fill=CARD, outline=CARD_EDGE)
        d.rectangle([x0, fy0, x0 + fw, fy0 + 4], fill=RED)
        tx = x0 + 12
        d.text((tx, fy0 + 12), tag, font=sans_b(11),
               fill=REGION_COLOUR.get(tag, INK))
        hl = text_wrap(d, head, serif_b(19), fw - 24)
        yy = draw_wrapped(d, tx, fy0 + 32, hl[:2], serif_b(19), INK, 22)
        bl = text_wrap(d, body, sans(12), fw - 24)
        draw_wrapped(d, tx, yy + 3, bl[:4], sans(12), GREY, 15)

    # ---- grid 6 x 5 ----
    gy0 = 464
    gw = (CW - 4 * 8) // 5
    gh = 70
    for i, (tag, head, body) in enumerate(GRID):
        r, c = divmod(i, 5)
        x0 = M + c * (gw + 8)
        y0 = gy0 + r * (gh + 8)
        d.rectangle([x0, y0, x0 + gw, y0 + gh], fill=CARD, outline=CARD_EDGE)
        tx = x0 + 9
        d.text((tx, y0 + 5), tag, font=sans_b(9),
               fill=REGION_COLOUR.get(tag, INK))
        hl = text_wrap(d, head, sans_b(12), gw - 18)
        yy = draw_wrapped(d, tx, y0 + 18, hl[:2], sans_b(12), INK, 13)
        bl = text_wrap(d, body, sans(10), gw - 18)
        draw_wrapped(d, tx, yy + 2, bl[:2], sans(10), GREY, 12)

    # ---- about box: fills the rest of the last grid row ----
    ay0 = gy0 + 5 * (gh + 8)
    ax0 = M + 1 * (gw + 8)
    d.rectangle([ax0, ay0, M + CW, ay0 + gh], fill=(232, 226, 210),
                outline=CARD_EDGE)
    d.text((ax0 + 12, ay0 + 6), "ABOUT THIS PAGE", font=sans_b(10), fill=RED)
    about = ("The Sunday Globe sums up one day of world news on a single page. "
             "Every story here was reported on Sunday 6 December 2026. The page "
             "is drawn in code and copied byte-for-byte to the output folder.")
    al = text_wrap(d, about, sans(11), M + CW - ax0 - 24)
    draw_wrapped(d, ax0 + 12, ay0 + 22, al[:2], sans(11), INK, 14)

    # ---- ticker + footer ----
    ty0 = gy0 + 6 * gh + 5 * 8 + 12
    d.rectangle([M, ty0, M + CW, ty0 + 36], fill=(232, 226, 210),
                outline=CARD_EDGE)
    tl = text_wrap(d, TICKER, sans(11), CW - 24)
    draw_wrapped(d, M + 12, ty0 + 4, tl[:2], sans(11), INK, 14)
    d.text((M, ty0 + 44), FOOTER, font=sans(11), fill=GREY)
    d.text((M + CW - 196, ty0 + 44), "THE SUNDAY GLOBE", font=sans_b(11),
           fill=INK)

    img.save(TARGET, "PNG", optimize=True)
    print("saved", TARGET, os.path.getsize(TARGET), "bytes")


if __name__ == "__main__":
    build()
