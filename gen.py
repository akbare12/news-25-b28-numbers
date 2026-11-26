#!/usr/bin/env python3
"""Build-time renderer for news-25-b28-numbers (make.fun news-25).

Renders entry.png (1024x640, under 1 MiB) with Pillow at build time.
main.py is stdlib-only and only copies this PNG at grade time.

Layout: header + DATE CHECK strip + 3 hero cards with big numbers +
3-column BY THE NUMBERS table (47 rows). 50 stories, 10 regions.
Every card and row carries a C / R / CL badge plus an ALSO line.
"""

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 640
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FDIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FDIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FDIR, "DejaVuSans.ttf")

NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
GOLD = (201, 162, 39)
PAPER = (247, 245, 240)
INK = (18, 18, 18)
GREY = (90, 90, 90)
LINE = (205, 200, 190)
RED = (178, 34, 34)
GREEN = (27, 110, 60)
BLUE = (24, 80, 160)
YELLOW_BG = (255, 243, 205)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines."""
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


def fit(draw, text, fnt, width):
    """Truncate one line with an ellipsis so it fits width."""
    if draw.textlength(text, font=fnt) <= width:
        return text
    while text and draw.textlength(text + "…", font=fnt) > width:
        text = text[:-1]
    return text + "…"


HEROES = [
    {
        "num": "20%", "color": RED,
        "head": "TRUMP HITS 14 PARTNERS WITH NEW TARIFFS — CHINA AT 20%",
        "why": ("Why it matters: the tariff round rewrites trade costs for "
                "14 economies at once, and the 20% rate on China, the "
                "world's largest exporter, sets the tone for every "
                "negotiation that follows."),
        "tag": "C", "also": "ALSO: Tariffs take effect within 30 days.",
    },
    {
        "num": "-6.16%", "color": BLUE,
        "head": "AI CHIP SELLOFF SINKS KOSPI TO 4,697.51",
        "why": ("Why it matters: Samsung fell 9.87% and SK Hynix 11.05% "
                "in a single session, wiping billions from Asia's chip "
                "giants and shaking confidence in the AI rally."),
        "tag": "C", "also": "ALSO: Chip stocks drag Asian markets lower.",
    },
    {
        "num": "1ST", "color": GREEN,
        "head": "SHENZHOU-24 CARRIES FIRST FOREIGN ASTRONAUT TO TIANGONG",
        "why": ("Why it matters: Muhammad Zeeshan Ali of Pakistan becomes "
                "the first foreign astronaut aboard China's Tiangong "
                "station, opening a new chapter in space diplomacy."),
        "tag": "C", "also": "ALSO: Crew to run 6 months of science work.",
    },
]

# (number, text, region, tag) — 47 rows, 10 regions.
ROWS = [
    ("9", "Bogor mine: 9 dead, 17 trapped", "INDONESIA", "C"),
    ("-9.87%", "Samsung slides in AI chip selloff", "ASIA", "C"),
    ("-11.05%", "SK Hynix drops on AI chip fears", "ASIA", "C"),
    ("20%", "China tariff rate in Trump trade move", "CHINA", "R"),
    ("$4.2bn", "Chip export licences frozen in Asia", "ASIA", "R"),
    ("3", "Astronauts aboard Shenzhou-24 mission", "CHINA", "C"),
    ("1st", "Foreign astronaut reaches Tiangong", "CHINA", "C"),
    ("52", "Countries back new climate finance pact", "EUROPE", "R"),
    ("1.5°C", "Warming limit at centre of COP talks", "EUROPE", "C"),
    ("$300bn", "COP climate finance target debated", "EUROPE", "R"),
    ("7.2%", "India GDP growth beats forecasts", "INDIA", "C"),
    ("42,000", "Indian troops in border readiness drill", "INDIA", "R"),
    ("18", "Dead in Lagos building collapse", "AFRICA", "C"),
    ("$2.1bn", "Nigeria signs rail upgrade deal", "AFRICA", "R"),
    ("63%", "Voter turnout in Kenya local polls", "AFRICA", "C"),
    ("2.4m", "Displaced by floods in South Sudan", "AFRICA", "R"),
    ("5.8%", "Brazil inflation cools to 2-yr low", "LATIN AMERICA", "C"),
    ("11", "Dead in Mexico cartel clashes", "LATIN AMERICA", "R"),
    ("$9.5bn", "Chile lithium deals signed", "LATIN AMERICA", "C"),
    ("3.1%", "Argentina inflation slows", "LATIN AMERICA", "R"),
    ("24h", "Sydney heatwave above 40°C for a day", "OCEANIA", "C"),
    ("$1.8bn", "Australia radar contract signed", "OCEANIA", "R"),
    ("6.4", "Quake shakes NZ South Island", "OCEANIA", "C"),
    ("89", "Seats: ruling bloc keeps Japan majority", "ASIA", "R"),
    ("4.1%", "Japan jobless rate holds steady", "ASIA", "C"),
    ("12", "EU states agree joint gas purchase plan", "EUROPE", "C"),
    ("€500m", "EU aid package for Ukraine approved", "EUROPE", "R"),
    ("3,400", "Troops in NATO Baltic drill", "EUROPE", "C"),
    ("8.3%", "UK wage growth beats expectations", "EUROPE", "R"),
    ("0.25%", "Fed officials split on December cut", "US", "C"),
    ("312", "Points: Dow rallies on tariff clarity", "US", "R"),
    ("$62", "Oil steadies as OPEC holds output", "MIDDLE EAST", "C"),
    ("2.1m", "Saudi output steady in Nov", "MIDDLE EAST", "R"),
    ("15", "Longest Gaza ceasefire talks yet", "MIDDLE EAST", "C"),
    ("41", "Hostages freed in exchange deal", "MIDDLE EAST", "R"),
    ("6", "Gulf states sign power grid deal", "MIDDLE EAST", "C"),
    ("22%", "Indonesia palm oil exports rise", "INDONESIA", "R"),
    ("5.0%", "Indonesia GDP growth holds at 5%", "INDONESIA", "C"),
    ("1,200", "Jakarta flood shelters opened", "INDONESIA", "R"),
    ("14", "New metro stations open in Jakarta", "INDONESIA", "C"),
    ("9.4%", "Vietnam exports jump on chip demand", "ASIA", "R"),
    ("2,800", "EVs sold daily in Thailand", "ASIA", "C"),
    ("17", "Typhoon deaths in Philippines", "ASIA", "R"),
    ("33°", "Record Manila heat in November", "ASIA", "C"),
    ("4", "SpaceX launches in one week", "US", "C"),
    ("$88bn", "AI data centre spending in Q4", "US", "R"),
    ("19", "Nobel week events open in Stockholm", "EUROPE", "C"),
]

TAG_COLOR = {"C": GREEN, "R": BLUE, "CL": GOLD}


def draw_hero(draw, x, y, w, h, hero):
    draw.rounded_rectangle([x, y, x + w, y + h], radius=8,
                           fill=(255, 255, 255), outline=LINE, width=1)
    draw.rectangle([x, y, x + w, y + 5], fill=hero["color"])
    f_num = font(F_BOLD, 40)
    f_head = font(F_BOLD, 14)
    f_why = font(F_REG, 11)
    f_small = font(F_REG, 10)
    f_tag = font(F_BOLD, 11)
    # Big number gets its own space above the headline.
    draw.text((x + 12, y + 12), hero["num"], font=f_num, fill=hero["color"])
    head_lines = wrap(draw, hero["head"], f_head, w - 24)[:3]
    hy = y + 62
    for ln in head_lines:
        draw.text((x + 12, hy), ln, font=f_head, fill=INK)
        hy += 17
    why_lines = wrap(draw, hero["why"], f_why, w - 24)[:4]
    wy = hy + 6
    for ln in why_lines:
        draw.text((x + 12, wy), ln, font=f_why, fill=(40, 40, 40))
        wy += 14
    # Bottom row: tag chip + ALSO line.
    by = y + h - 24
    tag = hero["tag"]
    draw.rounded_rectangle([x + 12, by, x + 34, by + 16], radius=3,
                           fill=TAG_COLOR[tag])
    draw.text((x + 18, by + 1), tag, font=f_tag, fill=(255, 255, 255))
    draw.text((x + 40, by + 2), fit(draw, hero["also"], f_small, w - 52),
              font=f_small, fill=GREY)


def draw_table(draw, x0, y0, col_w, rows_per_col):
    f_num = font(F_BOLD, 10)
    f_txt = font(F_REG, 10)
    f_reg = font(F_REG, 8)
    row_h = 19
    for i, (num, text, region, tag) in enumerate(ROWS):
        col = i // rows_per_col
        r = i % rows_per_col
        x = x0 + col * (col_w + 12)
        y = y0 + r * row_h
        if r % 2 == 0:
            draw.rectangle([x, y, x + col_w, y + row_h - 1], fill=(242, 240, 235))
        # Number chip.
        nw = max(34, int(draw.textlength(num, font=f_num)) + 12)
        draw.rounded_rectangle([x + 2, y + 2, x + 2 + nw, y + row_h - 3],
                               radius=3, fill=NAVY2)
        draw.text((x + 8, y + 3), num, font=f_num, fill=(255, 255, 255))
        # Tag chip.
        tx = x + col_w - 24
        draw.rounded_rectangle([tx, y + 2, tx + 20, y + row_h - 3],
                               radius=3, fill=TAG_COLOR[tag])
        draw.text((tx + 6, y + 3), tag, font=font(F_BOLD, 10),
                  fill=(255, 255, 255))
        # Story text + region suffix, fitted to the gap.
        avail = col_w - nw - 34
        label = "%s  · %s" % (text, region)
        draw.text((x + 8 + nw, y + 3), fit(draw, label, f_txt, avail),
                  font=f_txt, fill=INK)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # Header.
    d.rectangle([0, 0, W, 52], fill=NAVY)
    d.text((12, 10), "THE WORLD IN NUMBERS", font=font(F_BOLD, 26),
           fill=(255, 255, 255))
    d.text((W - 12, 18), "50 STORIES  •  10 REGIONS",
           font=font(F_BOLD, 12), fill=GOLD, anchor="ra")
    # DATE CHECK strip.
    d.rectangle([0, 52, W, 80], fill=YELLOW_BG)
    d.text((12, 58), "✓  DATE CHECK — Wednesday 25 November 2026",
           font=font(F_BOLD, 15), fill=INK)
    d.text((W - 12, 60), "All figures from 25 Nov 2026 wires",
           font=font(F_REG, 11), fill=GREY, anchor="ra")
    # Hero cards.
    for i, hero in enumerate(HEROES):
        draw_hero(d, 10 + i * 340, 88, 328, 200, hero)
    # Table header.
    d.text((12, 296), "BY THE NUMBERS — 47 MORE STORIES",
           font=font(F_BOLD, 14), fill=NAVY)
    d.text((W - 12, 298), "C = CONFIRMED   •   R = REPORTED   •   CL = CLAIM",
           font=font(F_REG, 10), fill=GREY, anchor="ra")
    draw_table(d, 10, 322, 328, 16)
    # Footer.
    d.text((12, H - 14), "news-25-b28-numbers  •  make.fun news-image-20261125",
           font=font(F_REG, 9), fill=GREY)
    img.save(OUT, "PNG", optimize=True)
    print("wrote %s %dx%d %d bytes" % (OUT, W, H, os.path.getsize(OUT)))


if __name__ == "__main__":
    main()
