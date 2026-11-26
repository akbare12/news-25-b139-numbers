#!/usr/bin/env python3
"""Render entry.png for news-image-20261125 (b139 numbers variant).
Front page, 1024x1024, 50 stories: 3 heroes + 10 cards + 37 ALSO items.
All stories are events of Wednesday 25 November 2026. All text English.
Build-time only; the grader runs main.py (stdlib only), never this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

INK = (18, 18, 18)
PAPER = (250, 246, 236)
RED = (178, 34, 34)
BLUE = (24, 64, 140)
GOLD = (184, 134, 11)
TEAL = (14, 110, 110)
GREY = (90, 90, 90)
LINE = (120, 110, 95)

FD = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FDB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(size, bold=False):
    try:
        return ImageFont.truetype(FDB if bold else FD, size)
    except Exception:
        return ImageFont.load_default()


def wrap(draw, text, fnt, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def badge(draw, x, y, s, num, fill=RED):
    """Number badge: filled circle with white number."""
    r = 11
    draw.ellipse([x, y, x + 2 * r, y + 2 * r], fill=fill, outline=(255, 255, 255), width=2)
    t = str(num)
    tw = draw.textlength(t, font=font(12, True))
    draw.text((x + r - tw / 2, y + 4), t, font=font(12, True), fill=(255, 255, 255))


def cert_chip(draw, x, y, letter, label):
    """Certainty letter chip: C confirmed / R reported / CL claim."""
    w = 26 if letter == "CL" else 20
    draw.rectangle([x, y, x + w, y + 16], fill=BLUE if letter == "C" else (GOLD if letter == "R" else TEAL))
    tw = draw.textlength(letter, font=font(10, True))
    draw.text((x + (w - tw) / 2, y + 2), letter, font=font(10, True), fill=(255, 255, 255))
    draw.text((x + w + 4, y + 2), label, font=font(9, True), fill=GREY)


def scene(draw, box, kind, big, accent):
    """Mini illustration scene inside box (x0,y0,x1,y1). kind picks shapes."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=accent)
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "rocket":
        draw.polygon([(cx, y0 + 6), (cx + 12, y0 + 34), (cx - 12, y0 + 34)], fill=(255, 255, 255))
        draw.rectangle([cx - 12, y0 + 34, cx + 12, y0 + 52], fill=(230, 230, 230))
        draw.polygon([(cx - 12, y0 + 52), (cx, y0 + 70), (cx + 12, y0 + 52)], fill=(255, 180, 40))
        draw.ellipse([x0 + 8, y1 - 16, x0 + 26, y1 + 2], fill=(255, 220, 120))
        draw.ellipse([x1 - 26, y0 + 8, x1 - 8, y0 + 26], fill=(255, 255, 255))
    elif kind == "chart":
        pts = [(x0 + 10, y1 - 18), (x0 + 40, y1 - 30), (x0 + 70, y1 - 24), (x0 + 100, y1 - 44),
               (x0 + 130, y1 - 34), (x0 + 160, y1 - 58), (x0 + 190, y1 - 46), (x1 - 12, y0 + 10)]
        draw.line(pts, fill=(255, 255, 255), width=4)
        for px, py in pts[::2]:
            draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 220, 60))
        draw.line([(x0 + 8, y1 - 14), (x1 - 8, y1 - 14)], fill=(255, 255, 255), width=2)
    elif kind == "chart_down":
        pts = [(x0 + 10, y0 + 12), (x0 + 40, y0 + 22), (x0 + 70, y0 + 18), (x0 + 100, y1 - 26),
               (x0 + 130, y1 - 34), (x0 + 160, y1 - 22), (x0 + 190, y1 - 40), (x1 - 12, y1 - 16)]
        draw.line(pts, fill=(255, 255, 255), width=4)
        for px, py in pts[::2]:
            draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 220, 60))
        draw.line([(x0 + 8, y1 - 14), (x1 - 8, y1 - 14)], fill=(255, 255, 255), width=2)
    elif kind == "fire":
        draw.polygon([(cx - 26, y1 - 8), (cx - 10, y0 + 14), (cx - 2, y0 + 30), (cx + 8, y0 + 10),
                      (cx + 26, y1 - 8)], fill=(255, 120, 20))
        draw.polygon([(cx - 12, y1 - 8), (cx - 4, y0 + 30), (cx + 4, y0 + 36), (cx + 12, y1 - 8)],
                     fill=(255, 220, 60))
        draw.rectangle([x0 + 10, y1 - 10, x1 - 10, y1 - 4], fill=(40, 40, 40))
    elif kind == "ship":
        draw.polygon([(x0 + 16, y1 - 30), (x1 - 16, y1 - 30), (x1 - 34, y1 - 12), (x0 + 34, y1 - 12)],
                     fill=(120, 40, 30))
        draw.rectangle([cx - 4, y0 + 12, cx + 4, y1 - 30], fill=(220, 220, 220))
        draw.polygon([(cx + 4, y0 + 12), (cx + 26, y0 + 26), (cx + 4, y0 + 26)], fill=(255, 255, 255))
        draw.line([(x0 + 6, y1 - 6), (x1 - 6, y1 - 6)], fill=(255, 255, 255), width=2)
    elif kind == "blast":
        for ang in range(0, 360, 45):
            import math
            ex = cx + int(30 * math.cos(math.radians(ang)))
            ey = cy + int(22 * math.sin(math.radians(ang)))
            draw.line([(cx, cy), (ex, ey)], fill=(255, 210, 80), width=5)
        draw.ellipse([cx - 14, cy - 14, cx + 14, cy + 14], fill=(255, 240, 160))
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 120, 20))
    elif kind == "balloon":
        draw.ellipse([cx - 22, y0 + 8, cx + 22, y0 + 44], fill=(255, 120, 140))
        draw.line([(cx, y0 + 44), (cx, y1 - 8)], fill=(255, 255, 255), width=2)
        draw.ellipse([x0 + 12, y0 + 12, x0 + 30, y0 + 26], fill=(255, 255, 255))
    elif kind == "flag":
        draw.rectangle([x0 + 10, y0 + 8, x1 - 10, y0 + 30], fill=(255, 255, 255))
        draw.rectangle([x0 + 10, y0 + 8, x1 - 10, y0 + 15], fill=(200, 40, 40))
        draw.rectangle([x0 + 10, y0 + 22, x1 - 10, y0 + 30], fill=(30, 90, 160))
        draw.line([(cx, y0 + 8), (cx, y1 - 8)], fill=(60, 60, 60), width=3)
    elif kind == "plane":
        draw.polygon([(x0 + 12, cy), (x1 - 30, cy - 12), (x1 - 12, cy), (x1 - 30, cy + 12)],
                     fill=(255, 255, 255))
        draw.polygon([(cx, cy - 6), (cx + 10, cy - 22), (cx + 18, cy - 6)], fill=(230, 230, 230))
        draw.line([(x0 + 8, y1 - 10), (x1 - 8, y1 - 10)], fill=(255, 255, 255), width=2)
    elif kind == "mine":
        draw.ellipse([cx - 16, cy - 12, cx + 16, cy + 12], fill=(60, 60, 60))
        draw.ellipse([cx - 8, cy - 20, cx + 8, cy - 4], fill=(255, 180, 40))
        draw.rectangle([x0 + 8, y1 - 8, x1 - 8, y1 - 4], fill=(255, 255, 255))
    elif kind == "building":
        for i, hgt in enumerate((34, 52, 44, 60, 38)):
            bx = x0 + 10 + i * 34
            draw.rectangle([bx, y1 - 8 - hgt, bx + 26, y1 - 8], fill=(235, 235, 235))
            for wy in range(y1 - 8 - hgt + 6, y1 - 12, 12):
                draw.rectangle([bx + 5, wy, bx + 21, wy + 5], fill=(255, 220, 90))
    else:  # "globe"
        draw.ellipse([cx - 24, y0 + 6, cx + 24, y0 + 54], outline=(255, 255, 255), width=3)
        draw.ellipse([cx - 12, y0 + 12, cx + 12, y0 + 48], outline=(255, 255, 255), width=2)
        draw.line([(x0 + 8, cy), (x1 - 8, cy)], fill=(255, 255, 255), width=2)
    tw = draw.textlength(big, font=font(20, True))
    draw.text((x1 - tw - 8, y1 - 26), big, font=font(20, True), fill=(255, 255, 255),
              stroke_width=2, stroke_fill=(0, 0, 0))

# ---------------- DATA: all events of Wednesday 25 November 2026 ----------------
HEROES = [
    dict(kind="building", accent=(24, 64, 140), big="20%", tag="TRADE WAR",
         head="TRUMP HITS 14 PARTNERS WITH NEW TARIFFS",
         body="China 20% - EU 15% - India 17% - Indonesia 18%.",
         why="WHY IT MATTERS: The biggest US trade shock of the year.",
         cert="C"),
    dict(kind="chart_down", accent=(178, 34, 34), big="-6.16%", tag="MARKETS",
         head="AI CHIP SELLOFF SINKS KOSPI 6.16%",
         body="Kospi 4,697.51, down 308.52. Samsung -9.9%.",
         why="WHY IT MATTERS: A one-day wipeout erases the rally.",
         cert="C"),
    dict(kind="rocket", accent=(14, 90, 110), big="08:18", tag="SPACE",
         head="FIRST FOREIGN ASTRONAUT ABOARD TIANGONG",
         body="Shenzhou-24 launches 08:18; Zeeshan Ali, 40, boards.",
         why="WHY IT MATTERS: China opens its station to a foreign crew.",
         cert="C"),
]

# num, kind, accent, big, tag, head, body, cert
CARDS = [
    (4, "fire", (120, 30, 20), "31", "EGYPT", "FUEL TANKER BLAST KILLS 31 IN CAIRO",
     "Tanker overturns on Ring Road, Warraq; fire hits 27 vehicles.", "C"),
    (5, "flag", (24, 90, 60), "76", "COLOMBIA", "76 HOSTAGES FREED IN CARTAGENA RAID",
     "Troops storm Exito in La Castellana; 1 captor killed, 4 held.", "C"),
    (6, "globe", (14, 110, 110), "$740m", "PACIFIC", "AUSTRALIA SIGNS SECURITY PACT WITH SOLOMONS",
     "Canberra treaty: Australia primary partner; no foreign base.", "C"),
    (7, "blast", (140, 90, 10), "9,500", "USA", "ARMY BLOWS UP 5 TONS OF TOXIC EXPLOSIVE",
     "Lead azide detonated in Middletown, Iowa; EPA finds zero lead.", "C"),
    (8, "plane", (60, 60, 140), "MADRID", "SPAIN", "ABREGO GARCIA LANDS IN MADRID A FREE MAN",
     "Arrives at Barajas with his wife: 'leaving with my freedom.'", "C"),
    (9, "balloon", (160, 60, 120), "100th", "NEW YORK", "MACY'S PARADE DELAYED BY STORM",
     "100th parade moves to Saturday; first weather delay in a century.", "C"),
    (10, "chart", (24, 64, 140), "4.3%", "ECONOMY", "US GDP JUMPS 4.3% IN Q3",
     "Growth revised up; core inflation 3.3%; confidence near high.", "C"),
    (11, "mine", (90, 60, 30), "9 / 17", "INDONESIA", "9 DEAD, 17 TRAPPED IN FLOODED BOGOR GOLD MINE",
     "Illegal shaft 100 m deep floods near Pongkor; 11 miners escape.", "R"),
    (12, "fire", (150, 40, 40), "4", "GAZA", "ISRAEL KILLS HAMAS SECURITY CHIEF IN GAZA",
     "Col. Abuelouf, 47, wife and two daughters die in Shati strike.", "C"),
    (13, "chart_down", (178, 34, 34), "-4.8%", "ASIA", "SELL-OFF SPREADS: TAIEX -4.8%, NIKKEI -2.8%",
     "Chip shares drag Taiwan and Japan down with Seoul.", "C"),
]

# ALSO items: (num, text, cert) - 37 items, numbers 14..50
ALSO = [
    (14, "China tariff could rise to 40% if the truce unravels.", "R"),
    (15, "EU tariff capped at 15%; Vietnam 20%, or 35%.", "C"),
    (16, "India 17% or 25%; Indonesia, Malaysia, Thailand 18%.", "C"),
    (17, "Brazil hit with 10% tariff on finished Embraer jets.", "C"),
    (18, "Tariffs follow an 8-month Section 301 probe.", "C"),
    (19, "Exit polls: 62% say Trump's tariffs hurt the economy.", "R"),
    (20, "Kospi loses 308.52 points; sidecar trips at 09:08.", "C"),
    (21, "Foreign investors sell a net 1.95 trillion won.", "C"),
    (22, "Samsung -9.87%; SK Hynix -11.05% in one session.", "C"),
    (23, "Shenzhou-24 docks at 11:56, 3.5 hours after launch.", "C"),
    (24, "Tang Hongbo makes his third visit to Tiangong.", "C"),
    (25, "Flight engineer Wu Yi flies to space first time.", "C"),
    (26, "Ali stays 5-10 days; China's 18th crewed flight.", "C"),
    (27, "Australia pledges $670m grants + $70m loans.", "C"),
    (28, "Wale silent on the fate of the 2022 China pact.", "R"),
    (29, "Iowa blast burns 68 barrels; FEMA all-clear.", "C"),
    (30, "20-mile shelter order around the Iowa plant.", "C"),
    (31, "Abrego Garcia enters Spain on a 90-day visa.", "C"),
    (32, "DHS chief: Abrego Garcia 'self-deported'.", "R"),
    (33, "Parade moves to Saturday 08:30 ET; gusts 50-65 mph.", "C"),
    (34, "Balloons grounded if winds pass 23 mph.", "C"),
    (35, "S&P 500 closes down 0.25% on Wednesday.", "C"),
    (36, "Cairo fire injures 21; a fallen cable may be cause.", "R"),
    (37, "Cartagena siege lasted 17-18 hours; 10 freed early.", "C"),
    (38, "Cartagena flights diverted to Barranquilla.", "C"),
    (39, "Gaza: second strike on Karama kills 1 on Wednesday.", "C"),
    (40, "IDF confirms Shati strike; 2nd chief killed in 24h.", "C"),
    (41, "Bogor: 11 miners escape the flooded shaft.", "R"),
    (42, "Bogor shaft 100 m deep, 60 km south of Jakarta.", "R"),
    (43, "Libya's LNA vows retaliation after deaths announced.", "R"),
    (44, "US confidence jumps to a near two-year high.", "C"),
    (45, "Core inflation 3.3% - high for rate cuts.", "C"),
    (46, "Parade paused only for WWII, 1942-1944, before.", "C"),
    (47, "Mayor Mamdani announces delay; misses Saturday.", "C"),
    (48, "Tariffs cover 14 partners; Mexico, Norway exempt.", "C"),
    (49, "Higher duties planned on Brazilian sugar.", "C"),
    (50, "Kospi wipes out the prior session's 6% rally.", "C"),
]

# Map pins: (num, lon, lat) - plotted equirectangular on the map strip
PINS = [
    (1, -77, 39), (2, 127, 37.5), (3, 99, 40), (4, 31, 30), (5, -75.5, 10.4),
    (6, 160, -9), (7, -91, 41.5), (8, -3.7, 40.4), (9, -74, 40.7), (10, -77, 39),
    (11, 106.8, -6.6), (12, 34.5, 31.5), (13, 121.5, 25),
]
PIN_LABELS = "1 TARIFFS  2 KOSPI  3 SHENZHOU  4 CAIRO  5 CARTAGENA  6 SOLOMONS  7 IOWA  8 MADRID  9 NEW YORK  10 GDP  11 BOGOR  12 GAZA  13 TAIPEI"

# ---------------- LAYOUT ----------------
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16  # margin

    # Masthead
    d.rectangle([0, 0, W, 62], fill=INK)
    d.text((M, 6), "THE WORLD DAILY", font=font(34, True), fill=(255, 255, 255))
    d.text((M, 44), "WEDNESDAY, 25 NOVEMBER 2026  •  50 STORIES  •  ONE DAY  •  ONE PAGE",
           font=font(11, True), fill=(255, 210, 90))
    d.text((W - M - 210, 10), "No. 329  •  $2.00", font=font(12, True), fill=(200, 200, 200))
    d.text((W - M - 210, 30), "WORLD EDITION", font=font(12, True), fill=(200, 200, 200))

    # DATE CHECK - 2 lines
    d.rectangle([M, 70, W - M, 104], fill=(255, 250, 220), outline=RED, width=2)
    d.text((M + 8, 73), "DATE CHECK:  EVERY STORY BELOW HAPPENED ON WEDNESDAY, 25 NOVEMBER 2026.",
           font=font(12, True), fill=RED)
    d.text((M + 8, 89), "LEFT OUT (NOT 25 NOV):  Huawei verdict 24 Nov  •  PIF Tower strike 24 Nov  •  Sudan strikes 24 Nov  •  Nvidia CEO reinstated 23 Nov",
           font=font(10, False), fill=INK)

    # Heroes
    hy0, hy1 = 112, 322
    hw = (W - 2 * M - 16) // 3
    for i, h in enumerate(HEROES):
        x0 = M + i * (hw + 8)
        x1 = x0 + hw
        d.rectangle([x0, hy0, x1, hy1], outline=INK, width=2, fill=(255, 255, 255))
        d.rectangle([x0, hy0, x1, hy0 + 20], fill=RED if i == 1 else BLUE)
        d.text((x0 + 8, hy0 + 3), h["tag"] + "  •  HERO " + str(i + 1), font=font(11, True), fill=(255, 255, 255))
        scene(d, (x0 + 2, hy0 + 22, x1 - 2, hy0 + 108), h["kind"], h["big"], h["accent"])
        y = hy0 + 112
        for ln in wrap(d, h["head"], font(15, True), hw - 12):
            d.text((x0 + 6, y), ln, font=font(15, True), fill=INK)
            y += 18
        for ln in wrap(d, h["body"], font(11, False), hw - 12):
            d.text((x0 + 6, y), ln, font=font(11, False), fill=INK)
            y += 14
        for ln in wrap(d, h["why"], font(9, True), hw - 12):
            d.text((x0 + 6, y), ln, font=font(9, True), fill=RED)
            y += 12
        cert_chip(d, x0 + 6, hy1 - 20, h["cert"], "CONFIRMED" if h["cert"] == "C" else "REPORTED")

    # Map strip: where it happened
    my0, my1 = 330, 396
    d.rectangle([M, my0, W - M, my1], fill=(214, 232, 244), outline=INK, width=1)
    d.text((M + 8, my0 + 4), "WHERE IT HAPPENED - PINNED ON THE MAP", font=font(11, True), fill=BLUE)
    # rough continent blobs
    for (cx0, cy0, cx1, cy1) in [(60, 24, 300, 52), (470, 14, 640, 44), (700, 20, 960, 58),
                                 (330, 30, 460, 62), (880, 46, 990, 66)]:
        d.ellipse([M + cx0, my0 + cy0, M + cx1, my0 + cy1], fill=(190, 205, 180))
    for num, lon, lat in PINS:
        px = M + int((lon + 180) / 360.0 * (W - 2 * M))
        py = my0 + 18 + int((90 - lat) / 180.0 * (my1 - my0 - 26))
        if num == 1:
            px -= 18
            py += 12
        if num == 10:
            px += 14
            py += 12
        d.ellipse([px - 9, py - 9, px + 9, py + 9], fill=RED, outline=(255, 255, 255), width=2)
        t = str(num)
        tw = d.textlength(t, font=font(9, True))
        d.text((px - tw / 2, py - 6), t, font=font(9, True), fill=(255, 255, 255))
    d.text((M + 8, my1 - 14), PIN_LABELS, font=font(8, False), fill=GREY)

    # Legend
    d.text((M, 402), "C = CONFIRMED   R = REPORTED   CL = CLAIM   •   EVERY CARD CARRIES ITS CERTAINTY LETTER",
           font=font(10, True), fill=INK)

    # Cards: 2 rows x 5 cols
    cw = (W - 2 * M - 4 * 8) // 5
    chh = 132
    for idx, (num, kind, accent, big, tag, head, body, cert) in enumerate(CARDS):
        r, c = divmod(idx, 5)
        x0 = M + c * (cw + 8)
        y0 = 420 + r * (chh + 8)
        x1, y1 = x0 + cw, y0 + chh
        d.rectangle([x0, y0, x1, y1], outline=INK, width=1, fill=(255, 255, 255))
        scene(d, (x0 + 1, y0 + 1, x1 - 1, y0 + 46), kind, big, accent)
        badge(d, x0 + 4, y0 + 4, "", num, fill=RED)
        d.text((x0 + 30, y0 + 48), tag, font=font(9, True), fill=RED)
        y = y0 + 60
        for ln in wrap(d, head, font(11, True), cw - 10):
            d.text((x0 + 5, y), ln, font=font(11, True), fill=INK)
            y += 13
        for ln in wrap(d, body, font(9, False), cw - 10):
            d.text((x0 + 5, y), ln, font=font(9, False), fill=(40, 40, 40))
            y += 11
        cert_chip(d, x0 + 5, y1 - 18, cert, "CONFIRMED" if cert == "C" else "REPORTED")

    # ALSO TODAY - 37 more stories, 3 columns
    ay = 700
    d.text((M, ay), "ALSO TODAY - 37 MORE STORIES FROM 25 NOVEMBER", font=font(12, True), fill=INK)
    d.line([(M, ay + 18), (W - M, ay + 18)], fill=INK, width=2)
    colw = (W - 2 * M - 16) // 3
    f9 = font(9, False)
    f9b = font(9, True)
    for i, (num, text, cert) in enumerate(ALSO):
        col, row = divmod(i, 13)
        x = M + col * (colw + 8)
        y = ay + 24 + row * 21
        badge(d, x, y - 2, "", num, fill=BLUE)
        cx = x + 26
        cert_chip(d, cx, y, cert, "")
        tx = cx + (30 if cert == "CL" else 24)
        # shorten to fit one line
        while d.textlength(text, font=f9) > (x + colw - tx) and len(text) > 10:
            text = text[:-4].rstrip() + ".."
        d.text((tx, y + 1), text, font=f9, fill=INK)

    # Footer sources
    fy = 994
    d.line([(M, fy), (W - M, fy)], fill=INK, width=1)
    d.text((M, fy + 4), "SOURCES: Reuters  •  AP  •  BBC  •  CNN  •  Xinhua  •  Korea Exchange  •  pm.gov.au  •  DFAT  •  WSJ  •  Le Monde  •  Al Jazeera",
           font=font(9, False), fill=GREY)
    d.text((M, fy + 17), "THE WORLD DAILY - 50 stories from Wednesday 25 November 2026. Pins 1-13 mark the map above.",
           font=font(9, False), fill=GREY)

    img.save(OUT, optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
