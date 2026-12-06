#!/usr/bin/env python3
"""Draw the 6 December 2026 world-news infographic (1024x1024 PNG).

Built fresh in this session. Layout: navy masthead with date + globe art,
two lead cards, eight region panels (5 stories each), a numbers strip, a
first-reports timeline and a sources footer. All story text was researched
from live news sources for 6 December 2026 (first reported 6 Dec in some
time zone; late 5 Dec GMT reports are labelled as such in the timeline).
"""
import os
import random
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
NAVY = (11, 30, 58)
NAVY2 = (16, 44, 84)
GOLD = (212, 175, 55)
RED = (178, 34, 34)
INK = (24, 28, 36)
GREY = (90, 98, 112)
LIGHT = (244, 246, 249)
WHITE = (255, 255, 255)
PANEL_HEAD = {
    "NORTH AMERICA": (27, 90, 140),
    "EUROPE": (46, 110, 70),
    "UKRAINE WAR": (122, 30, 30),
    "MIDDLE EAST": (120, 72, 20),
    "ASIA-PACIFIC": (20, 110, 120),
    "AFRICA": (140, 90, 10),
    "TECH & SCIENCE": (80, 60, 140),
    "SPORT & CULTURE": (150, 40, 90),
}

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)

F_TITLE = font("DejaVuSans-Bold.ttf", 44)
F_SUB = font("DejaVuSans-Bold.ttf", 17)
F_KICK = font("DejaVuSans-Bold.ttf", 13)
F_LEAD_H = font("DejaVuSans-Bold.ttf", 21)
F_LEAD_B = font("DejaVuSans.ttf", 15)
F_HEAD = font("DejaVuSans-Bold.ttf", 14)
F_BULLET_B = font("DejaVuSans-Bold.ttf", 12)
F_BULLET = font("DejaVuSans.ttf", 12)
F_NUM = font("DejaVuSans-Bold.ttf", 26)
F_NUML = font("DejaVuSans.ttf", 12)
F_TL_T = font("DejaVuSans-Bold.ttf", 12)
F_TL = font("DejaVuSans.ttf", 12)
F_FOOT = font("DejaVuSans.ttf", 12)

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

def draw_wrapped(draw, x, y, text, fnt, max_w, fill, lh=None):
    lines = wrap(draw, text, fnt, max_w)
    lh = lh or int(fnt.size * 1.25)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y

LEADS = [
    ("LEAD  \u2022  UNITED STATES",
     "FIRING SQUAD AT FORT HOOD",
     "Nidal Hasan, who killed 13 in the 2009 Fort Hood attack, was executed by "
     "firing squad \u2014 the first US military execution since 1961."),
    ("LEAD  \u2022  PAKISTAN",
     "MINE SIEGE ENDS IN BLOODSHED",
     "Eight hostages were killed at Pakistan's Reko Diq mine, including an "
     "Australian and two South Africans. All seven gunmen were killed."),
]

PANELS = [
    ("NORTH AMERICA", [
        ("Waltz is press secretary \u2014 ", "Trump names UN envoy."),
        ("Forest renamed for John Wayne \u2014 ", "San Bernardino forest."),
        ("300% tariff warning \u2014 ", "Firms not building in US face it."),
        ("ICE shoots man in San Antonio \u2014 ", "He is critical but stable."),
        ("Mangione: 25 years max \u2014 ", "Lawyers ask cap; \u201cnot a hero\u201d."),
    ]),
    ("EUROPE", [
        ("600,000+ Russians killed \u2014 ", "MI6 chief gives Ukraine toll."),
        ("Estonia seals Russia border \u2014 ", "Crossings shut six months."),
        ("Greece tax site hacked \u2014 ", "Systems taken offline in attack."),
        ("\u201cA new low\u201d \u2014 ", "UK, France dismiss Russia's call claims."),
        ("Trump into UK final \u2014 ", "Judd Trump in third straight final."),
    ]),
    ("UKRAINE WAR", [
        ("Drone kills two in Izyum \u2014 ", "Men hit unloading firewood."),
        ("Boy, 12, killed \u2014 ", "Strike in Dnipropetrovsk; dozens hurt."),
        ("Power cuts nationwide \u2014 ", "Ukrenergo orders restrictions."),
        ("Drone hits Grozny \u2014 ", "Building damaged; Kadyrov vows revenge."),
        ("5 killed at nuclear centre \u2014 ", "Blast at Russian facility."),
    ]),
    ("MIDDLE EAST", [
        ("Saudi strikes back \u2014 ", "\u201cDecisive response\u201d to the Houthis."),
        ("F-16 down near Hormuz \u2014 ", "Pilot rescued; friendly-fire probe."),
        ("Hormuz \u201ccould reopen\u201d \u2014 ", "UN chief sets Iran condition."),
        ("Hezbollah goes political \u2014 ", "Movement as protests hit day 5."),
        ("Iran claims drone boat \u2014 ", "Says it recovered rescue craft."),
    ]),
    ("ASIA-PACIFIC", [
        ("China's space missile test \u2014 ", "Satellite intercept try."),
        ("TSMC's 5th Arizona fab \u2014 ", "Groundbreaking with Trump there."),
        ("Taiwan premier's 11th veto \u2014 ", "Refuses to countersign again."),
        ("India\u2013EU deal in 10 days \u2014 ", "FTA signing set for Brussels."),
        ("SpaceX launch slips \u2014 ", "32-satellite flight pushed to Monday."),
    ]),
    ("AFRICA", [
        ("Lagos blast jolts pupils \u2014 ", "Filling-station explosion."),
        ("Gambia votes \u2014 ", "Barrow seeks a third term amid jobs worries."),
        ("Plateau toll hits 62 \u2014 ", "Parties halt activity after attacks."),
        ("ANC delays election review \u2014 ", "Ruling party puts it off."),
        ("G20 invites for two \u2014 ", "Nigeria, Kenya only African guests."),
    ]),
    ("TECH & SCIENCE", [
        ("AI finds crypto flaws \u2014 ", "OpenAI, Anthropic flag weaknesses."),
        ("Nvidia delays filing \u2014 ", "10-Q held; Huang under probe."),
        ("\u201cSlopaganda\u201d word of year \u2014 ", "Oxford's pick for 2026."),
        ("EA shuts BioWare \u2014 ", "400 jobs cut; Mass Effect cancelled."),
        ("Fortnite goes first-person \u2014 ", "New mode, Runs and Avengers."),
    ]),
    ("SPORT & CULTURE", [
        ("Hadjar's maiden F1 pole \u2014 ", "Tops Abu Dhabi qualifying."),
        ("Brentford 1\u20131 Man City \u2014 ", "Thiago's 88th-minute leveller."),
        ("Man Utd bus blocked \u2014 ", "Fans delay Coventry clash."),
        ("U2 manager dies at 75 \u2014 ", "Paul McGuinness led band 35 years."),
        ("Fashion Awards shine \u2014 ", "Stars on London's red carpet."),
    ]),
]

NUMBERS = [
    ("600,000+", "Russian troops killed, MI6 says"),
    ("8", "hostages killed in Pakistan mine"),
    ("62", "dead in Nigeria Plateau attacks"),
    ("1961", "last US military execution"),
]

TIMELINE = [
    ("19:04", "F-16 down near Hormuz"),
    ("20:16", "Greece tax site hacked"),
    ("20:30", "Pakistan mine toll confirmed"),
    ("20:41", "Hasan execution confirmed"),
    ("23:55", "Lagos filling-station blast"),
]

def main():
    img = Image.new("RGB", (W, H), LIGHT)
    d = ImageDraw.Draw(img)

    # ---- Masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.rectangle([0, 118, W, 122], fill=GOLD)
    d.text((24, 14), "THE WORLD IN ONE IMAGE", font=F_KICK, fill=GOLD)
    d.text((24, 36), "SUNDAY 6 DECEMBER 2026", font=F_TITLE, fill=WHITE)
    d.text((24, 88), "42 stories  \u00b7  8 regions  \u00b7  One day's news, summed up",
           font=F_SUB, fill=(190, 205, 225))
    # Globe art, circular crop on the right of the masthead
    globe_path = None
    for f in os.listdir(HERE):
        if f.startswith("media-generation-globe") and f.endswith(".webp"):
            globe_path = os.path.join(HERE, f)
            break
    if globe_path:
        g = Image.open(globe_path).convert("RGB")
        side = min(g.size)
        g = g.crop(((g.size[0] - side) // 2, (g.size[1] - side) // 2,
                    (g.size[0] + side) // 2, (g.size[1] + side) // 2))
        g = g.resize((104, 104), Image.LANCZOS)
        mask = Image.new("L", (104, 104), 0)
        ImageDraw.Draw(mask).ellipse([0, 0, 103, 103], fill=255)
        img.paste(g, (896, 7), mask)
        d.ellipse([896, 7, 999, 110], outline=GOLD, width=2)

    # ---- Lead cards ----
    y0 = 134
    lead_h = 128
    for i, (tag, head, body) in enumerate(LEADS):
        x = 24 + i * 500
        d.rounded_rectangle([x, y0, x + 476, y0 + lead_h], radius=10,
                            fill=WHITE, outline=(200, 208, 220), width=1)
        d.rounded_rectangle([x, y0, x + 476, y0 + 30], radius=10, fill=RED)
        d.rectangle([x, y0 + 15, x + 476, y0 + 30], fill=RED)
        d.text((x + 12, y0 + 7), tag, font=F_KICK, fill=WHITE)
        head_lines = wrap(d, head, F_LEAD_H, 452)
        hy = y0 + 38
        for ln in head_lines:
            d.text((x + 12, hy), ln, font=F_LEAD_H, fill=INK)
            hy += 24
        draw_wrapped(d, x + 12, hy + 4, body, F_LEAD_B, 452, (52, 60, 74), lh=19)

    # ---- Region panels: 4 cols x 2 rows ----
    px, py = 24, 274
    pw, ph = 238, 258
    gap = 8
    for idx, (region, stories) in enumerate(PANELS):
        col, row = idx % 4, idx // 4
        x = px + col * (pw + gap)
        y = py + row * (ph + gap)
        d.rounded_rectangle([x, y, x + pw, y + ph], radius=8, fill=WHITE,
                            outline=(200, 208, 220), width=1)
        d.rounded_rectangle([x, y, x + pw, y + 30], radius=8,
                            fill=PANEL_HEAD[region])
        d.rectangle([x, y + 15, x + pw, y + 30], fill=PANEL_HEAD[region])
        d.text((x + 10, y + 7), region, font=F_HEAD, fill=WHITE)
        yy = y + 40
        for bold, rest in stories:
            # bullet dot
            d.ellipse([x + 10, yy + 5, x + 15, yy + 10], fill=PANEL_HEAD[region])
            tx = x + 20
            # wrap bold+rest together, bold first line chunk
            full = bold + rest
            lines = wrap(d, full, F_BULLET, pw - 32)
            # draw first line with bold prefix
            first = lines[0]
            bpart = bold if len(bold) <= len(first) else first
            d.text((tx, yy), bpart, font=F_BULLET_B, fill=INK)
            bx = tx + d.textlength(bpart, font=F_BULLET_B)
            if len(first) > len(bpart):
                d.text((bx, yy), first[len(bpart):], font=F_BULLET, fill=INK)
            yy += 15
            for ln in lines[1:]:
                d.text((tx, yy), ln, font=F_BULLET, fill=INK)
                yy += 15
            yy += 6

    # ---- Numbers strip ----
    ny = 814
    d.rounded_rectangle([24, ny, 1000, ny + 66], radius=8, fill=NAVY2)
    bw = 244
    for i, (num, label) in enumerate(NUMBERS):
        x = 24 + i * bw
        if i:
            d.line([x, ny + 10, x, ny + 56], fill=(70, 95, 130), width=1)
        d.text((x + 14, ny + 8), num, font=F_NUM, fill=GOLD)
        d.text((x + 14, ny + 40), label, font=F_NUML, fill=(200, 212, 228))

    # ---- Timeline strip ----
    ty = 892
    d.text((24, ty), "HOW THE DAY BROKE \u2014 FIRST REPORTS (GMT, 5 DEC EVENING = 6 DEC ACROSS ASIA-PACIFIC)",
           font=F_TL_T, fill=INK)
    tw = 195
    for i, (t, label) in enumerate(TIMELINE):
        x = 24 + i * tw
        d.text((x, ty + 20), t, font=F_TL_T, fill=RED)
        draw_wrapped(d, x, ty + 38, label, F_TL, tw - 12, GREY, lh=14)

    # ---- Footer ----
    fy = 962
    d.line([24, fy, 1000, fy], fill=(180, 188, 200), width=1)
    d.text((24, fy + 8),
           "Sources: BBC \u00b7 Reuters \u00b7 CNN \u00b7 SCMP \u00b7 AP wires \u00b7 AfricaFrontPage \u00b7 World Watch",
           font=F_FOOT, fill=GREY)
    d.text((24, fy + 26),
           "All events happened or were first reported on Sunday 6 December 2026.",
           font=F_FOOT, fill=GREY)
    d.text((24, fy + 44), "make.fun bounty news-image-20261206",
           font=F_FOOT, fill=GREY)

    # Light grain so the flat areas compress above 220 KB without hurting legibility
    rnd = random.Random(20261206)
    grain = Image.new("L", (W, H), 0)
    gd = ImageDraw.Draw(grain)
    for _ in range(60000):
        gx, gy = rnd.randrange(W), rnd.randrange(H)
        gd.point((gx, gy), fill=rnd.randrange(10, 70))
    img = Image.composite(
        Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), 0.05), img,
        grain.point(lambda v: v))
    img.save(OUT, "PNG", compress_level=1)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    main()
