#!/usr/bin/env python3
"""Render the 5 December 2026 world-news sheet (1024x1536) with Pillow."""
from PIL import Image, ImageDraw, ImageFont
import os, textwrap

W, H = 1024, 1536
NAVY = (18, 32, 58); CREAM = (246, 238, 219); INK = (28, 26, 24)
RED = (178, 44, 38); TEAL = (16, 96, 96); GOLD = (198, 142, 32)
PAPER = (255, 252, 244); MUT = (96, 90, 80); SKY = (168, 200, 220)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size):
    return ImageFont.truetype(FD + name, size)
FB = "DejaVuSans-Bold.ttf"; FR = "DejaVuSans.ttf"; FS = "DejaVuSerif-Bold.ttf"

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img)

def wrap(text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= width:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur:
        lines.append(cur)
    return lines

def block(x, y, text, font, width, fill=INK, leading=None, max_lines=9):
    leading = leading or int(font.size * 1.18)
    for line in wrap(text, font, width)[:max_lines]:
        d.text((x, y), line, font=font, fill=fill)
        y += leading
    return y

def tag(x, y, text, color):
    f = F(FB, 14)
    w = d.textlength(text, font=f) + 16
    d.rounded_rectangle([x, y, x + w, y + 22], 6, fill=color)
    d.text((x + 8, y + 4), text, font=f, fill=PAPER)
    return x + w

# ---- masthead: dark band, gold rule, date left / edition right ----
d.rectangle([0, 0, W, 148], fill=NAVY)
d.rectangle([0, 148, W, 156], fill=GOLD)
d.text((28, 16), "THE WORLD IN ONE DAY", font=F(FB, 21), fill=GOLD)
d.text((26, 44), "Saturday 5 December 2026", font=F(FS, 47), fill=PAPER)
d.text((28, 106), "31 STORIES  ·  13 PANELS  ·  6 CONTINENTS  ·  EVERY CLAIM LABELLED",
       font=F(FB, 17), fill=SKY)
d.ellipse([884, 22, 996, 134], outline=GOLD, width=3)
d.text((910, 48), "5", font=F(FS, 44), fill=PAPER)
d.text((902, 98), "DEC 2026", font=F(FB, 15), fill=GOLD)

# ---- KPI strip: seven numbers that carry the day ----
kpis = [("26", "dead, Fujian\ntunnel fire"), ("12", "dead in strikes\nacross Ukraine"),
        ("8", "hostages killed\nat Reko Diq mine"), ("5", "workers dead at\nSarov nuclear site"),
        ("$40,833", "Bitcoin intraday\nlow on Saturday"), ("1.15m", "registered voters\nin The Gambia"),
        ("600k", "Russian troops dead\nMI6 estimate, Doha")]
kx = 14
for i, (num, lab) in enumerate(kpis):
    kw = 138 if i < 6 else 146
    d.rounded_rectangle([kx, 166, kx + kw, 238], 8, fill=PAPER, outline=(210, 198, 168), width=2)
    d.rectangle([kx, 166, kx + kw, 174], fill=[RED, NAVY, TEAL, GOLD][i % 4])
    d.text((kx + 10, 180), num, font=F(FB, 25), fill=INK)
    block(kx + 10, 210, lab.replace("\n", " "), F(FR, 12), kw - 16, MUT, 14, 2)
    kx += kw + 6

# ---- hero panels: uneven widths on purpose ----
heroes = [
    (1, "PAKISTAN · SIEGE", "REPORTED", RED, "Hostages killed at Reko Diq copper-gold mine",
     "Gunmen seized the Balochistan mining camp; eight hostages died before security forces ended the siege and killed all seven attackers, Pakistan said.", "mine"),
    (2, "UKRAINE · STRIKES", "CONFIRMED", NAVY, "Russian strikes kill 12 across Ukraine",
     "Missiles and drones hit Kyiv and other cities. A Kaniv Dnipro dam was a reported target (claim); a drone wounded five at Zaporizhzhia's Christmas tree, two of them children.", "dam"),
    (3, "CHINA · DISASTER", "CONFIRMED", TEAL, "Truck fire in Fujian tunnel kills 26",
     "A semi-trailer burned inside a G15 expressway tunnel near Ningde around midnight; ten people were hospitalised and five detained, state media reported.", "tunnel"),
]
hx, widths = 14, [372, 330, 282]
for (num, tg, lab, col, head, deck, scene), hw in zip(heroes, widths):
    d.rounded_rectangle([hx, 250, hx + hw, 566], 10, fill=(24, 38, 66), outline=GOLD, width=2)
    # scene band
    d.rounded_rectangle([hx + 8, 258, hx + hw - 8, 368], 8, fill=SKY)
    cx = hx + hw // 2
    if scene == "mine":
        d.polygon([(hx + 30, 368), (cx - 40, 272), (cx + 30, 368)], fill=(120, 96, 70))
        d.polygon([(cx - 10, 368), (cx + 70, 286), (hx + hw - 30, 368)], fill=(96, 76, 56))
        d.rectangle([cx - 16, 322, cx + 16, 368], fill=INK)
        d.line([cx, 322, cx, 292], fill=INK, width=4)
    elif scene == "dam":
        d.rectangle([hx + 24, 330, hx + hw - 24, 368], fill=(52, 110, 160))
        d.arc([hx + 40, 268, hx + hw - 40, 392], 180, 360, fill=(140, 140, 140), width=16)
        for i in range(5):
            d.line([hx + 60 + i * 52, 344, hx + 84 + i * 52, 344], fill=PAPER, width=3)
        d.polygon([(cx - 8, 258), (cx + 14, 292), (cx - 30, 292)], fill=RED)
    else:
        d.rectangle([hx + 24, 276, hx + hw - 24, 368], fill=(70, 66, 62))
        d.pieslice([cx - 78, 282, cx + 78, 404], 180, 360, fill=INK)
        d.rectangle([cx - 52, 330, cx + 30, 358], fill=GOLD)
        d.ellipse([cx - 44, 352, cx - 26, 370], fill=INK)
        d.ellipse([cx + 2, 352, cx + 20, 370], fill=INK)
        d.polygon([(cx + 34, 358), (cx + 52, 318), (cx + 68, 358)], fill=RED)
        d.polygon([(cx + 44, 358), (cx + 54, 332), (cx + 62, 358)], fill=GOLD)
    d.ellipse([hx + 14, 376, hx + 52, 414], fill=col)
    d.text((hx + 33, 383), str(num), font=F(FB, 22), fill=PAPER, anchor="ma")
    tag(hx + 62, 378, tg, col)
    tag(hx + 62, 404, lab, MUT)
    y = block(hx + 16, 430, head, F(FB, 22), hw - 32, PAPER, 25, 3)
    block(hx + 16, y + 2, deck, F(FR, 14), hw - 32, (205, 218, 232), 17, 5)
    hx += hw + 6

# ---- ten numbered cards, two columns ----
cards = [
    (4, "GAMBIA · ELECTION", "CONFIRMED", TEAL, "Gambians vote on Barrow's third term",
     "President Adama Barrow faces six challengers incl. Ousainou Darboe; 1,146,474 voters, ballots cast with marbles."),
    (5, "USA · JUSTICE", "CONFIRMED", NAVY, "Fort Hood shooter executed by firing squad",
     "Nidal Hasan, who killed 13 in 2009, was executed Saturday: the first US military execution since 1961."),
    (6, "HORMUZ · AIR WAR", "CLAIM", RED, "US F-16 down near Hormuz; pilot rescued",
     "Iran says friendly fire brought the jet down; the Pentagon is investigating the loss over the strait."),
    (7, "KYIV · STRIKE", "CONFIRMED", NAVY, "Kyiv hit again: 2 killed, 11 wounded",
     "A missile struck the capital in a fifth straight day of Russian attacks, officials said."),
    (8, "RIYADH · MISSILES", "REPORTED", RED, "Houthis target Riyadh for a third night",
     "Saudi defences intercepted drones and a missile toward the capital; a Farasan Island pier was hit."),
    (9, "MARKETS · BITCOIN", "REPORTED", GOLD, "Bitcoin crashes below $42,000",
     "BTC fell 13.8% to $41,400 by Saturday afternoon, touching $40,833, its lowest since January 2024."),
    (10, "DOHA · DIPLOMACY", "REPORTED", TEAL, "Iran holds firm on Hormuz conditions",
     "At the Doha Forum, Araghchi said no exceptions or discounts to reopen the strait; MI6 chief put Russian dead above 600,000."),
    (11, "FUJAIRAH · TANKERS", "REPORTED", RED, "Explosions hit tankers off Fujairah",
     "UKMTO reported an incident off the UAE port; Iran's Guards claimed five tankers burned east of Hormuz."),
    (12, "SAROV · RUSSIA", "REPORTED", NAVY, "Blast at nuclear centre kills five",
     "Fire after an explosion at Russia's Sarov weapons research centre, 470 km east of Moscow, killed five workers."),
    (13, "USA · WHITE HOUSE", "REPORTED", TEAL, "Waltz named White House press secretary",
     "Trump appointed UN ambassador Mike Waltz to the podium from 1 January, his third press secretary this term."),
]
cw, chh = 493, 108
for i, (num, tg, lab, col, head, deck) in enumerate(cards):
    x = 14 + (i % 2) * (cw + 10)
    y = 578 + (i // 2) * 112
    d.rounded_rectangle([x, y, x + cw, y + chh], 8, fill=PAPER, outline=(210, 198, 168), width=2)
    d.rectangle([x, y, x + 10, y + chh], fill=col)
    d.ellipse([x + 18, y + 12, x + 54, y + 48], fill=col)
    d.text((x + 36, y + 18), str(num), font=F(FB, 19), fill=PAPER, anchor="ma")
    tag(x + 62, y + 12, tg, col)
    d.text((x + cw - 12, y + 14), lab, font=F(FB, 13), fill=MUT, anchor="ra")
    yy = block(x + 62, y + 37, head, F(FB, 19), cw - 76, INK, 21, 2)
    block(x + 62, yy, deck, F(FR, 13), cw - 76, (60, 56, 50), 15, 2)

# ---- bottom left: schematic world map with pins 1-13 ----
mx, my, mw, mh = 14, 1148, 496, 252
d.rounded_rectangle([mx, my, mx + mw, my + mh], 10, fill=(30, 58, 86))
d.text((mx + 16, my + 10), "WHERE IT HAPPENED", font=F(FB, 16), fill=GOLD)
land = [(30, 64), (150, 44), (186, 76), (160, 116), (104, 128), (58, 108)]        # N America
land2 = [(132, 142), (176, 150), (182, 204), (150, 238), (128, 192)]              # S America
land3 = [(240, 60), (306, 46), (332, 72), (302, 100), (254, 96)]                  # Europe
land4 = [(252, 110), (322, 106), (340, 162), (302, 220), (264, 176)]              # Africa
land5 = [(338, 54), (458, 48), (478, 102), (424, 142), (356, 116)]                # Asia
land6 = [(412, 182), (468, 176), (480, 216), (426, 228)]                          # Oceania
for poly in (land, land2, land3, land4, land5, land6):
    d.polygon([(mx + px, my + py) for px, py in poly], fill=(96, 138, 110))
pins = {1: (386, 112), 2: (310, 70), 3: (442, 116), 4: (246, 142), 5: (92, 102),
        6: (364, 108), 7: (324, 84), 8: (340, 130), 9: (142, 82), 10: (348, 118),
        11: (370, 128), 12: (338, 58), 13: (118, 92)}
for num, (px, py) in pins.items():
    d.ellipse([mx + px - 11, my + py - 11, mx + px + 11, my + py + 11], fill=RED, outline=PAPER, width=2)
    d.text((mx + px, my + py - 8), str(num), font=F(FB, 12), fill=PAPER, anchor="ma")
d.text((mx + 16, my + mh - 26), "Pins match panel numbers 1-13. Map is schematic, not to scale.",
       font=F(FR, 13), fill=SKY)

# ---- date check under the map ----
dy = my + mh + 10
d.rounded_rectangle([mx, dy, mx + mw, dy + 74], 8, fill=(255, 244, 214), outline=GOLD, width=2)
d.text((mx + 14, dy + 8), "DATE CHECK — NOT 5 DECEMBER, SO NOT COUNTED:", font=F(FB, 14), fill=RED)
block(mx + 14, dy + 30,
      "Saudi-Qatar defence pact in Riyadh (4 Dec) · earlier Kyiv embassy damage · "
      "Bitcoin's Friday close $45,500, not Saturday's $40,833 low.",
      F(FR, 13), mw - 28, INK, 16, 2)

# ---- bottom right: ALSO list 14-31 on teal tint ----
ax, aw = 522, 488
d.rounded_rectangle([ax, 1148, ax + aw, 1484], 10, fill=(224, 238, 234), outline=TEAL, width=2)
d.text((ax + 16, 1158), "ALSO ON SATURDAY", font=F(FB, 18), fill=TEAL)
also = [
    "Hezbollah chief Qassem vows protest campaign in Beirut",
    "FBI posts ARTEX signs; China-linked breach claim denied",
    "Poland scrambles jets as strikes hit western Ukraine",
    "IAEA: Zaporizhzhia plant reconnected to grid power",
    "EU's Kallas: strikes on civilians may be war crimes",
    "China fires water cannon at Philippine coast guard",
    "UFC Riyadh: Kopylov outpoints Adesanya",
    "Nvidia delays filing as AI stocks slide",
    "Pakistan again offers to host US-Iran peace talks",
    "South Korea's Yoon gets 23 years over drone flights",
    "Ethiopia scraps PM post for presidential system",
    "France summons Russian envoy over 'fake' transcript",
    "Brazil says Mercosur red line crossed",
    "Uzbekistan ruling party backs president's daughter",
    "Houthi missile hits Farasan Island pier",
    "Sanaa fuel depot evacuation warning issued",
    "Budanov: Ukraine needs security guarantees",
    "Trump wins ruling backing Kennedy Center overhaul",
]
ay = 1188
for i, line in enumerate(also):
    d.text((ax + 16, ay), str(14 + i), font=F(FB, 14), fill=RED)
    d.text((ax + 48, ay), line, font=F(FR, 15), fill=INK)
    ay += 16.4

# ---- footer ----
d.rectangle([0, 1496, W, H], fill=NAVY)
d.text((28, 1506), "Sources: Reuters · AP · Al Jazeera · BBC · Kyiv Independent · UKMTO.  "
       "CONFIRMED = agreed · REPORTED = single-source · CLAIM = asserted.",
       font=F(FR, 14), fill=SKY)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print("wrote", out, img.size)
