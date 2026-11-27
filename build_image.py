#!/usr/bin/env python3
"""Frost Front Page — 27 November 2026 world news, drawn with PIL.

Draws a 1024x1024 newspaper front page: masthead, one lead story,
twelve story cards with small drawn pictograms, and a one-line brief
list. No photos, no downloaded assets — every mark is drawn by code.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 232)
INK = (17, 17, 17)
MUTED = (90, 84, 70)
RULE = (60, 56, 48)
ACCENT = (158, 28, 28)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_icon(d, kind, x, y, s, color):
    """Small pictogram drawn from shapes. (x, y) is the top-left, s the size."""
    u = s / 10.0
    if kind == "drone":
        d.ellipse([x + 1 * u, y + 1 * u, x + 3 * u, y + 3 * u], outline=color, width=2)
        d.ellipse([x + 7 * u, y + 1 * u, x + 9 * u, y + 3 * u], outline=color, width=2)
        d.rectangle([x + 3 * u, y + 4 * u, x + 7 * u, y + 6 * u], fill=color)
        d.line([x + 2 * u, y + 2 * u, x + 4 * u, y + 5 * u], fill=color, width=2)
        d.line([x + 8 * u, y + 2 * u, x + 6 * u, y + 5 * u], fill=color, width=2)
        d.line([x + 2 * u, y + 8 * u, x + 8 * u, y + 8 * u], fill=color, width=2)
    elif kind == "explosion":
        cx, cy = x + 5 * u, y + 5 * u
        for i in range(8):
            import math
            ang = math.pi * i / 4
            d.line([cx, cy, cx + 4.2 * u * math.cos(ang), cy + 4.2 * u * math.sin(ang)],
                   fill=color, width=2)
        d.ellipse([x + 3.5 * u, y + 3.5 * u, x + 6.5 * u, y + 6.5 * u], fill=color)
    elif kind == "storm":
        d.ellipse([x + 1 * u, y + 2 * u, x + 5 * u, y + 6 * u], outline=color, width=2)
        d.ellipse([x + 4 * u, y + 1 * u, x + 9 * u, y + 6 * u], outline=color, width=2)
        d.line([x + 2 * u, y + 7 * u, x + 2 * u, y + 9 * u], fill=color, width=2)
        d.line([x + 5 * u, y + 7 * u, x + 5 * u, y + 9 * u], fill=color, width=2)
        d.line([x + 8 * u, y + 7 * u, x + 8 * u, y + 9 * u], fill=color, width=2)
    elif kind == "ballot":
        d.rectangle([x + 1 * u, y + 3 * u, x + 9 * u, y + 9 * u], outline=color, width=2)
        d.line([x + 1 * u, y + 3 * u, x + 9 * u, y + 3 * u], fill=color, width=3)
        d.line([x + 3 * u, y + 5 * u, x + 4.5 * u, y + 7 * u], fill=color, width=2)
        d.line([x + 4.5 * u, y + 7 * u, x + 8 * u, y + 4 * u], fill=color, width=2)
    elif kind == "migration":
        d.line([x + 1 * u, y + 5 * u, x + 8 * u, y + 5 * u], fill=color, width=3)
        d.polygon([(x + 8 * u, y + 3 * u), (x + 9.5 * u, y + 5 * u), (x + 8 * u, y + 7 * u)], fill=color)
        d.line([x + 1 * u, y + 8 * u, x + 5 * u, y + 8 * u], fill=color, width=2)
    elif kind == "gavel":
        d.line([x + 2 * u, y + 8 * u, x + 8 * u, y + 2 * u], fill=color, width=3)
        d.rectangle([x + 1 * u, y + 1 * u, x + 4 * u, y + 4 * u], fill=color)
        d.line([x + 1 * u, y + 9 * u, x + 9 * u, y + 9 * u], fill=color, width=2)
    elif kind == "ship":
        d.polygon([(x + 1 * u, y + 6 * u), (x + 9 * u, y + 6 * u), (x + 7.5 * u, y + 9 * u),
                   (x + 2.5 * u, y + 9 * u)], outline=color, width=2)
        d.line([x + 5 * u, y + 1 * u, x + 5 * u, y + 6 * u], fill=color, width=2)
        d.polygon([(x + 5 * u, y + 1.5 * u), (x + 8 * u, y + 4 * u), (x + 5 * u, y + 4 * u)], fill=color)
    elif kind == "virus":
        d.ellipse([x + 2.5 * u, y + 2.5 * u, x + 7.5 * u, y + 7.5 * u], outline=color, width=2)
        for dx, dy in [(5, 0.5), (5, 9), (0.5, 5), (9, 5), (2, 2), (8, 2), (2, 8), (8, 8)]:
            d.line([x + 5 * u, y + 5 * u, x + dx * u, y + dy * u], fill=color, width=2)
        d.ellipse([x + 4 * u, y + 4 * u, x + 6 * u, y + 6 * u], fill=color)
    elif kind == "chess":
        for r in range(2):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([x + (1 + c * 2) * u, y + (1 + r * 4) * u,
                                 x + (3 + c * 2) * u, y + (5 + r * 4) * u], fill=color)
        d.rectangle([x + 1 * u, y + 1 * u, x + 9 * u, y + 9 * u], outline=color, width=2)
    elif kind == "satellite":
        d.rectangle([x + 3.5 * u, y + 3.5 * u, x + 6.5 * u, y + 6.5 * u], fill=color)
        d.rectangle([x + 0.5 * u, y + 4 * u, x + 3 * u, y + 6 * u], outline=color, width=2)
        d.rectangle([x + 7 * u, y + 4 * u, x + 9.5 * u, y + 6 * u], outline=color, width=2)
        d.line([x + 6 * u, y + 3 * u, x + 9 * u, y + 0.5 * u], fill=color, width=2)
    elif kind == "building":
        d.polygon([(x + 1 * u, y + 1 * u), (x + 5 * u, y + 1 * u), (x + 5 * u, y + 9 * u),
                   (x + 1 * u, y + 9 * u)], outline=color, width=2)
        d.polygon([(x + 5.5 * u, y + 4 * u), (x + 9 * u, y + 6 * u), (x + 9 * u, y + 9 * u),
                   (x + 5.5 * u, y + 9 * u)], outline=color, width=2)
        d.line([x + 2 * u, y + 3 * u, x + 4 * u, y + 3 * u], fill=color, width=2)
        d.line([x + 2 * u, y + 6 * u, x + 4 * u, y + 6 * u], fill=color, width=2)
    elif kind == "rocket":
        d.polygon([(x + 5 * u, y + 0.5 * u), (x + 7 * u, y + 4 * u), (x + 5 * u, y + 6.5 * u),
                   (x + 3 * u, y + 4 * u)], outline=color, width=2)
        d.polygon([(x + 3 * u, y + 4 * u), (x + 1.5 * u, y + 7 * u), (x + 3.5 * u, y + 5.5 * u)], fill=color)
        d.polygon([(x + 7 * u, y + 4 * u), (x + 8.5 * u, y + 7 * u), (x + 6.5 * u, y + 5.5 * u)], fill=color)
        d.line([x + 4 * u, y + 8 * u, x + 6 * u, y + 8 * u], fill=color, width=2)
    elif kind == "scales":
        d.line([x + 5 * u, y + 1 * u, x + 5 * u, y + 8 * u], fill=color, width=2)
        d.line([x + 2 * u, y + 1 * u, x + 8 * u, y + 1 * u], fill=color, width=2)
        d.line([x + 2 * u, y + 1 * u, x + 1 * u, y + 4 * u], fill=color, width=2)
        d.line([x + 2 * u, y + 1 * u, x + 3 * u, y + 4 * u], fill=color, width=2)
        d.line([x + 8 * u, y + 1 * u, x + 7 * u, y + 4 * u], fill=color, width=2)
        d.line([x + 8 * u, y + 1 * u, x + 9 * u, y + 4 * u], fill=color, width=2)
        d.line([x + 3 * u, y + 9 * u, x + 7 * u, y + 9 * u], fill=color, width=2)


# (tag, colour, icon, headline, summary)
CARDS = [
    ("GAZA", (158, 28, 28), "explosion",
     "Hamas weighs reply after Israel kills 10 in Gaza",
     "Ten people were killed in Israeli strikes, Reuters reports, as Hamas considers its response under the fragile ceasefire."),
    ("WEATHER", (31, 90, 140), "storm",
     "Storm wrecks Thanksgiving travel across the US",
     "A huge storm forced the Macy's parade to be postponed for the first time and left more than 500,000 homes without power."),
    ("NEW ZEALAND", (31, 90, 60), "ballot",
     "New Zealand counts its final election votes",
     "Final results land today, including about 400,000 special votes, deciding if the coalition keeps its slim 67-seat majority."),
    ("BRITAIN", (90, 50, 140), "migration",
     "UK net migration falls to lowest since 1997",
     "Net migration dropped to its lowest level since 1997, excluding the pandemic years, new figures show."),
    ("FRANCE", (120, 70, 20), "gavel",
     "Depardieu to stand trial over alleged rape",
     "A French court rules Gérard Depardieu will face trial over an alleged 2018 rape of an actress."),
    ("SPAIN", (31, 90, 140), "ship",
     "Tanker capsizes off Ibiza; one dead",
     "A diesel tanker carrying up to 7,000 tonnes capsized near Ibiza, killing one person, the BBC reports."),
    ("HEALTH", (158, 28, 28), "virus",
     "Ebola in Congo passes 12,000 cases",
     "The epidemic has now topped 12,000 cases, and unrest has forced some responders to leave the area."),
    ("CHESS", (60, 56, 48), "chess",
     "Gukesh, Sindarov draw marathon Game 3",
     "The world title match stays level after three games, with a marathon draw in the third game."),
    ("SPACE", (31, 90, 140), "satellite",
     "Belgium opens Europe's biggest satellite factory",
     "The new plant can build 500 satellites — the largest such factory on the continent."),
    ("PAKISTAN", (120, 70, 20), "building",
     "Karachi building collapse kills three",
     "A six-storey building collapsed in Karachi, killing three people and injuring 14."),
    ("TECH", (60, 56, 48), "rocket",
     "Musk: two SpaceX shares for every US child",
     "Elon Musk says every child in the United States will receive two shares in SpaceX."),
    ("INDIA", (158, 28, 28), "scales",
     "India top court rules on PMLA attachments",
     "The Supreme Court says a judicial member must sit on the bench to confirm a PMLA attachment."),
]

BRIEFS = [
    "Trump unveils new tariffs on excess industrial capacity",
    "Russia hits Kyiv with ballistic missiles, mayor says",
    "Saudi Arabia intercepts two Houthi missiles aimed at Riyadh",
    "Nepal declares 4,000 missing landslide victims dead",
    "EU leaders discuss new financial aid for Ukraine",
    "India approves ₹11,000-crore factory-equipment scheme",
    "Kim Jong Un vows permanent nuclear armament",
    "Black Friday sales begin; half of deals 'no cheaper'",
    "Barrett to captain All Blacks for first time against England",
    "India A meet Sri Lanka A in Asia Cup Rising Stars semi-final",
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    mx = 24
    cw = W - 2 * mx

    # ---- Masthead ----
    f_mast = font(SERIF_B, 62)
    d.text((W // 2, 30), "FROST FRONT PAGE", font=f_mast, fill=INK, anchor="mt")
    d.line([mx, 104, W - mx, 104], fill=RULE, width=3)
    f_date = font(SANS_B, 27)
    d.text((W // 2, 112), "FRIDAY, 27 NOVEMBER 2026", font=f_date, fill=ACCENT, anchor="mt")
    f_sub = font(SANS, 15)
    d.text((W // 2, 148), "THE WORLD IN ONE PAGE  •  ALL STORIES FIRST REPORTED TODAY",
           font=f_sub, fill=MUTED, anchor="mt")
    d.line([mx, 172, W - mx, 172], fill=RULE, width=2)

    # ---- Lead story ----
    ly, lh = 184, 160
    d.rectangle([mx, ly, W - mx, ly + lh], outline=RULE, width=2)
    d.rectangle([mx, ly, W - mx, ly + 30], fill=ACCENT)
    f_tag = font(SANS_B, 16)
    d.text((mx + 12, ly + 5), "MIDDLE EAST  •  LEAD STORY", font=f_tag, fill=(255, 255, 255))
    draw_icon(d, "drone", W - mx - 118, ly + 44, 96, (90, 50, 20))
    f_lead = font(SERIF_B, 30)
    lead_lines = wrap(d, "Iranian drone strike kills two Italians in Kuwait",
                      f_lead, cw - 150)
    y = ly + 38
    for ln in lead_lines:
        d.text((mx + 12, y), ln, font=f_lead, fill=INK)
        y += 35
    f_sum = font(SANS, 16)
    sum_lines = wrap(d, "Kuwait says an Iranian drone hit a site in the country, killing two "
                        "Italian workers. Tehran denies responsibility.",
                     f_sum, cw - 150)
    for ln in sum_lines:
        d.text((mx + 12, y), ln, font=f_sum, fill=(40, 38, 34))
        y += 22

    # ---- Story card grid: 3 columns x 4 rows ----
    gx, gy = mx, 356
    gap = 10
    card_w = (cw - 2 * gap) // 3
    card_h = 122
    f_ctag = font(SANS_B, 13)
    f_chead = font(SANS_B, 18)
    f_csum = font(SANS, 13)
    for i, (tag, colour, icon, head, summ) in enumerate(CARDS):
        r, c = divmod(i, 3)
        x = gx + c * (card_w + gap)
        yy = gy + r * (card_h + gap)
        d.rectangle([x, yy, x + card_w, yy + card_h], outline=RULE, width=1)
        d.line([x, yy, x + card_w, yy], fill=colour, width=4)
        d.text((x + 10, yy + 10), tag, font=f_ctag, fill=colour)
        draw_icon(d, icon, x + card_w - 52, yy + 8, 42, colour)
        head_lines = wrap(d, head, f_chead, card_w - 64)
        y2 = yy + 30
        for ln in head_lines[:2]:
            d.text((x + 10, y2), ln, font=f_chead, fill=INK)
            y2 += 20
        sum_lines = wrap(d, summ, f_csum, card_w - 20)
        for ln in sum_lines[:3]:
            d.text((x + 10, y2), ln, font=f_csum, fill=(40, 38, 34))
            y2 += 15

    # ---- Brief list ----
    by = gy + 4 * card_h + 3 * gap + 6
    d.line([mx, by, W - mx, by], fill=RULE, width=2)
    f_bhead = font(SANS_B, 16)
    d.text((mx, by + 6), "ALSO TODAY — IN BRIEF", font=f_bhead, fill=INK)
    f_brief = font(SANS, 14)
    col_w = (cw - 20) // 2
    for i, item in enumerate(BRIEFS):
        col, row = divmod(i, 5)
        x = mx + col * (col_w + 20)
        yb = by + 30 + row * 18
        d.text((x, yb), "•  " + item, font=f_brief, fill=(40, 38, 34))

    # ---- Footer ----
    fy = by + 30 + 5 * 18 + 6
    d.line([mx, fy, W - mx, fy], fill=RULE, width=1)
    f_foot = font(SANS, 11)
    d.text((W // 2, fy + 6),
           "Sources: NYT, BBC, Reuters, The Guardian, AP, Newstalk ZB  •  Frost Front Page, 27 Nov 2026",
           font=f_foot, fill=MUTED, anchor="mt")

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()
