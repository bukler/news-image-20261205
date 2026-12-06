#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page.

Draws a newspaper-style single image (1024x1024) from the verified
story table below. Deterministic: same input, same bytes. Run with
`python3 render.py` — writes entry.png next to this file.

Layout: a navy masthead, a three-box lead strip, then the twelve
region cards stacked in three balanced columns, and a sources footer.
Card heights are measured from the wrapped text, so nothing overflows.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

# --- palette ---------------------------------------------------------------
PAPER = (250, 247, 238)
INK = (24, 24, 22)
NAVY = (18, 38, 66)
NAVY_SOFT = (38, 62, 94)
RUST = (176, 58, 32)
GOLD = (196, 148, 44)
MUTED = (96, 92, 84)
RULE = (178, 170, 156)
CARD = (255, 253, 247)
LEAD_BG = (236, 228, 210)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_B = FONT_DIR + "DejaVuSerif-Bold.ttf"
SANS_B = FONT_DIR + "DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


# --- the day's verified stories -------------------------------------------
# Every item happened or was first reported on 5 December 2026.
LEADS = [
    ("FORT HOOD EXECUTION",
     "US Army executes Nidal Hasan by firing squad",
     "The 2009 Fort Hood shooter, 56, was pronounced dead at 2:17pm EST."),
    ("GULF ON EDGE",
     "Houthi missile hits Saudi Red Sea port; tankers struck off UAE",
     "Coalition hits back at Sanaa; Iran claims five tankers hit in Hormuz."),
    ("MI6: 600,000 RUSSIAN TROOPS KILLED",
     "Britain's spy chief puts Russian casualties past 1.6 million",
     "Blaise Metreweli warns of \"catastrophic\" AI risks at the Doha Forum."),
]

CARDS = [
    ("NORTH AMERICA", [
        ("Mangione: \"certainly not a hero\"",
         "Sentencing memo asks for no more than 25 years."),
        ("Brooklyn Bridge march for slain chef",
         "New Yorkers honour chef Liang Jie Cai."),
        ("F-16 loss probed as friendly fire",
         "US investigates jet downed near Oman."),
    ]),
    ("LATIN AMERICA", [
        ("Machado convoy stoned in Venezuela",
         "Vehicles damaged on pilgrimage; no injuries."),
    ]),
    ("WESTERN EUROPE", [
        ("France to halve Russian tourist visas",
         "Paris tightens diplomat controls from 2027."),
    ]),
    ("EASTERN EUROPE", [
        ("12 killed as Russia hits Dnipro dam",
         "Kaniv hydro plant hit in overnight wave."),
        ("Drone hits Christmas-tree crowd",
         "Five hurt in Zaporizhzhia, incl. a girl, 2."),
        ("Kremlin wants EU clarity on talks",
         "Moscow stalls on Ukraine talks format."),
    ]),
    ("MIDDLE EAST", [
        ("Saudi coalition answers Houthi strike",
         "Farasan pier hit; Sanaa struck, two killed."),
        ("Houthis threaten Riyadh tower, Aramco",
         "Saree vows strikes if Sanaa is hit."),
        ("Tanker hit off Fujairah; crew safe",
         "MT Desh Viraat struck; all 33 crew safe."),
        ("Iran open to diplomacy, in Doha",
         "Araghchi: US must choose talks or war."),
        ("Iran, Saudi ministers meet in Doha",
         "Top diplomats talk amid Houthi fighting."),
        ("Gaza floods hit 12 displacement camps",
         "Storms expose 4,000+; meningitis surges."),
    ]),
    ("AFRICA", [
        ("Gambia votes; Barrow seeks 3rd term",
         "1,773 stations open; results due Sunday."),
        ("23 die as migrant boat sinks off Tunisia",
         "Four of the dead were children."),
        ("Scuffles in Somalia's parliament",
         "MPs clash over electoral law changes."),
    ]),
    ("SOUTH ASIA", [
        ("Reko Diq siege ends; 8 hostages killed",
         "Pakistan retakes mine camp; 7 attackers dead."),
    ]),
    ("EAST ASIA", [
        ("Tunnel truck fire kills 26 in China",
         "Fujian tunnel blaze traps vehicles."),
    ]),
    ("SOUTHEAST ASIA", [
        ("China water-cannons Philippine ship",
         "Vessel hit twice inside Philippine EEZ."),
        ("Philippines wins first Miss Charm",
         "Apriel Smith crowned in Ho Chi Minh City."),
    ]),
    ("OCEANIA", [
        ("Australia's southeast braces for fire",
         "Heatwave's second day; fire danger high."),
    ]),
    ("SPORT", [
        ("Ghana, South Africa near Women's WC",
         "Playoff wins in Morocco; both on 9 points."),
        ("Seahawks' Price tears ACL",
         "Rookie running back out for the season."),
    ]),
    ("UN & WORLD", [
        ("Doha Forum opens amid mediation stall",
         "Qatar: US-Iran talks hit a stalemate."),
    ]),
]

# Columns balance the twelve cards by story count (8 / 8 / 9 items).
COLUMNS = [
    ["NORTH AMERICA", "LATIN AMERICA", "WESTERN EUROPE",
     "SOUTH ASIA", "EAST ASIA", "OCEANIA"],
    ["EASTERN EUROPE", "AFRICA", "SOUTHEAST ASIA"],
    ["MIDDLE EAST", "SPORT", "UN & WORLD"],
]

FOOTER_SOURCES = ("Sources: AP, Reuters, AFP, Al Jazeera, CNN, The Hindu, Kyiv Independent, "
                  "Gulf News, GMA News, The Straits Times, Arab News, The Manila Times.")
FOOTER_NOTE = ("Every story above happened or was first reported on Saturday 5 December 2026. "
               "Dec 4 events — the US jobs report, Friday's market sell-off, the joint Ukraine-talks "
               "statement — were left out on purpose. Six single-sourced items were dropped.")


# --- drawing helpers ---------------------------------------------------------
def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def card_height(draw, items, inner_w):
    """Height of one card body, measured from the wrapped lines."""
    h = 30  # section heading + rule
    for head, detail in items:
        h += 15 * len(wrap(draw, "• " + head, font(SANS_B, 12), inner_w))
        h += 14 * len(wrap(draw, detail, font(SANS, 11), inner_w))
        h += 4
    return h + 6


def draw_masthead(d):
    d.rectangle([0, 0, W, 116], fill=NAVY)
    d.rectangle([0, 116, W, 120], fill=GOLD)
    d.text((28, 15), "THE WORLD IN ONE IMAGE", font=font(SERIF_B, 44), fill=PAPER)
    d.text((28, 70), "SATURDAY 5 DECEMBER 2026  ·  28 VERIFIED STORIES  ·  12 REGIONS",
           font=font(SANS_B, 17), fill=(214, 204, 178))
    d.text((W - 28, 19), "$100", font=font(SERIF_B, 40), fill=GOLD, anchor="ra")
    d.text((W - 28, 65), "make.fun bounty", font=font(SANS, 15),
           fill=(214, 204, 178), anchor="ra")


def draw_leads(d):
    y0, hgt = 134, 146
    col_w = (W - 56 - 2 * 14) // 3
    for i, (kicker, head, detail) in enumerate(LEADS):
        x = 28 + i * (col_w + 14)
        d.rectangle([x, y0, x + col_w, y0 + hgt], fill=LEAD_BG, outline=RULE, width=1)
        d.rectangle([x, y0, x + col_w, y0 + 5], fill=RUST)
        d.text((x + 12, y0 + 13), kicker, font=font(SANS_B, 13), fill=RUST)
        head_lines = wrap(d, head, font(SANS_B, 17), col_w - 24)
        for j, ln in enumerate(head_lines):
            d.text((x + 12, y0 + 36 + j * 21), ln, font=font(SANS_B, 17), fill=INK)
        dy = y0 + 38 + len(head_lines) * 21
        for j, ln in enumerate(wrap(d, detail, font(SANS, 13), col_w - 24)):
            d.text((x + 12, dy + j * 17), ln, font=font(SANS, 13), fill=MUTED)


def draw_columns(d, top, bottom):
    """Stack each column's cards; returns the lowest y reached."""
    col_w = (W - 56 - 2 * 14) // 3
    gap = 8
    lookup = {label: items for label, items in CARDS}
    lowest = top
    for ci, labels in enumerate(COLUMNS):
        x = 28 + ci * (col_w + 14)
        y = top
        for label in labels:
            items = lookup[label]
            h = card_height(d, items, col_w - 26)
            d.rectangle([x, y, x + col_w, y + h], fill=CARD, outline=RULE, width=1)
            d.rectangle([x, y, x + 4, y + h], fill=NAVY_SOFT)
            d.text((x + 14, y + 7), label, font=font(SANS_B, 13), fill=NAVY)
            d.line([x + 14, y + 27, x + col_w - 12, y + 27], fill=RULE, width=1)
            cy = y + 33
            for head, detail in items:
                for ln in wrap(d, "• " + head, font(SANS_B, 12), col_w - 26):
                    d.text((x + 14, cy), ln, font=font(SANS_B, 12), fill=INK)
                    cy += 15
                for ln in wrap(d, detail, font(SANS, 11), col_w - 26):
                    d.text((x + 14, cy), ln, font=font(SANS, 11), fill=MUTED)
                    cy += 14
                cy += 4
            y += h + gap
        lowest = max(lowest, y - gap)
    return lowest


def draw_numbers(d, y):
    """A by-the-numbers strip filling the space under the columns."""
    stats = [
        ("600,000+", "Russian troops killed, MI6 says"),
        ("26", "killed in the Fujian tunnel fire"),
        ("23", "drowned as a migrant boat sank off Tunisia"),
        ("12", "killed in Russian strikes on Ukraine"),
    ]
    hgt = 62
    cell_w = (W - 56 - 3 * 10) // 4
    for i, (num, cap) in enumerate(stats):
        x = 28 + i * (cell_w + 10)
        d.rectangle([x, y, x + cell_w, y + hgt], fill=LEAD_BG, outline=RULE, width=1)
        d.text((x + 10, y + 7), num, font=font(SERIF_B, 22), fill=RUST)
        for j, ln in enumerate(wrap(d, cap, font(SANS, 11), cell_w - 20)):
            d.text((x + 10, y + 34 + j * 14), ln, font=font(SANS, 11), fill=MUTED)
    return y + hgt


def draw_footer(d, y):
    d.line([28, y, W - 28, y], fill=RULE, width=1)
    y += 8
    for ln in wrap(d, FOOTER_SOURCES, font(SANS, 12), W - 56):
        d.text((28, y), ln, font=font(SANS, 12), fill=MUTED)
        y += 15
    y += 2
    for ln in wrap(d, FOOTER_NOTE, font(SANS, 12), W - 56):
        d.text((28, y), ln, font=font(SANS, 12), fill=MUTED)
        y += 15
    return y


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    draw_masthead(d)
    draw_leads(d)
    cards_end = draw_columns(d, 294, H)
    nums_end = draw_numbers(d, cards_end + 10)
    end = draw_footer(d, nums_end + 10)
    assert end <= H - 4, f"layout overflows: footer ends at {end}"
    img.save(OUT, format="PNG", optimize=True)


if __name__ == "__main__":
    main()
